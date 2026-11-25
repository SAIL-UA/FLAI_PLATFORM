import express from 'express';
import fetch from 'node-fetch';
import cors from 'cors';
import dotenv from 'dotenv';
import fs from 'fs/promises';
import { spawn } from 'child_process'; // <-- Import spawn
import path from 'path'; // <-- Import path for resolving script path

import { fileURLToPath } from 'url';

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);

const rootEnvPath = path.resolve(__dirname, '../.env');
dotenv.config({ path: rootEnvPath });

const app = express();
const port = 3001;

app.use(cors());
app.use(express.json()); // <-- Add this to parse JSON request bodies


// CSP Middleware
app.use((req, res, next) => {
    res.setHeader(
        'Content-Security-Policy',
        "default-src 'self'; " +
        "connect-src 'self' https://weather.googleapis.com https://api.water.noaa.gov https://api.mapbox.com https://events.mapbox.com; " +
        "script-src 'self' 'unsafe-inline' https://cdn.tailwindcss.com https://api.mapbox.com; " +
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com https://api.mapbox.com; " +
        "font-src 'self' https://fonts.gstatic.com; " +
        "img-src 'self' data: blob:; " +
        "worker-src 'self' blob:;"
    );
    next();
});

// Serve static files
app.use(express.static('.'));
app.use('/map', express.static('.')); // Fix for 404s when accessed via /map proxy

// Serve PDF reports
const reportsPath = path.resolve(__dirname, 'AI_assistance_map/results');
app.use('/map/AI_assistance_map/results', express.static(reportsPath));
app.use('/AI_assistance_map/results', express.static(reportsPath)); // Fallback


// Helper function to calculate the rough center (centroid) of a county polygon
function getCentroid(coordinates) {
    // ...(keep existing function)...
    const polygon = coordinates[0];
    let lonSum = 0;
    let latSum = 0;
    for (const [lon, lat] of polygon) {
        lonSum += lon;
        latSum += lat;
    }
    return {
        lat: latSum / polygon.length,
        lon: lonSum / polygon.length,
    };
}
// --- ADD THIS NEW HELPER FUNCTION ---
/**
 * Calculates the simple center (centroid) of a county feature's geometry.
 * Handles both Polygon and MultiPolygon shapes.
 */
function getCountyCenter(feature) {
    const geometryType = feature.geometry.type;
    const coordinates = feature.geometry.coordinates;
    let lonSum = 0;
    let latSum = 0;
    let pointCount = 0;

    if (geometryType === 'Polygon') {
        // coordinates[0] is the outer ring
        coordinates[0].forEach(coord => {
            lonSum += coord[0]; // lng
            latSum += coord[1]; // lat
            pointCount++;
        });
    } else if (geometryType === 'MultiPolygon') {
        // Iterate through each polygon in the multipolygon
        coordinates.forEach(polygon => {
            // polygon[0] is the outer ring of that specific polygon
            polygon[0].forEach(coord => {
                lonSum += coord[0]; // lng
                latSum += coord[1]; // lat
                pointCount++;
            });
        });
    }

    if (pointCount === 0) {
        // Fallback to Alabama's center just in case
        return { lng: -86.9, lat: 32.8 };
    }

    return {
        lng: lonSum / pointCount,
        lat: latSum / pointCount
    };
}

// --- /api/forecast cache (Google Weather per-county precipitation prediction) ---
// ponytail: single-process in-memory cache, fine for this one server instance.
let forecastCache = { data: null, timestamp: 0 };
const FORECAST_CACHE_DURATION = 30 * 60 * 1000; // 30 minutes

async function fetchForecastData() {
    console.log("Fetching 10-day Google Weather forecast from Google API...");

    const apiKey = process.env.GOOGLE_API;
    if (!apiKey) {
        throw new Error('GOOGLE_API key not found on server.');
    }

    const geojsonTemplate = JSON.parse(await fs.readFile('precipitation-data/2020/january.geojson', 'utf-8'));

    // Request Imperial units (Fahrenheit, Inches) directly from the API
    const API_BASE_URL = `https://weather.googleapis.com/v1/forecast/days:lookup?days=10&unitsSystem=IMPERIAL&key=${apiKey}`;

    const promises = geojsonTemplate.features.map(feature => {
        const centroid = getCentroid(feature.geometry.coordinates);
        const API_URL = `${API_BASE_URL}&location.latitude=${centroid.lat}&location.longitude=${centroid.lon}`;
        return fetch(API_URL).then(response => response.ok ? response.json() : null);
    });

    const results = await Promise.all(promises);
    console.log(`Successfully fetched data from Google for ${results.filter(r => r).length} of 67 counties.`);

    // Use actual number of forecast days returned by the API (may be less than 10)
    const maxDays = Math.max(...results.filter(r => r?.forecastDays).map(r => r.forecastDays.length), 0);
    console.log(`Google Weather API returned up to ${maxDays} forecast days.`);

    const forecastDays = [];
    for (let dayIndex = 0; dayIndex < maxDays; dayIndex++) {

        const dayFeatures = results.map((countyData, featureIndex) => {
            const feature = geojsonTemplate.features[featureIndex];
            let valueForMap = 0;

            if (countyData && countyData.forecastDays && countyData.forecastDays.length > dayIndex) {
                const dayForecast = countyData.forecastDays[dayIndex];

                let total_precip_inches = 0;

                // Add daytime precipitation (qpf.quantity is inches when unitsSystem=IMPERIAL)
                if (dayForecast.daytimeForecast?.precipitation?.qpf?.quantity) {
                    total_precip_inches += dayForecast.daytimeForecast.precipitation.qpf.quantity;
                }
                // Add nighttime precipitation
                if (dayForecast.nighttimeForecast?.precipitation?.qpf?.quantity) {
                    total_precip_inches += dayForecast.nighttimeForecast.precipitation.qpf.quantity;
                }

                valueForMap = total_precip_inches;
            }

            return {
                ...feature,
                properties: {
                    ...feature.properties,
                    predicted_precipitation_inches: valueForMap,
                },
            };
        });

        forecastDays.push({ type: 'FeatureCollection', features: dayFeatures });
    }

    console.log("Successfully processed Google Weather data into daily GeoJSONs.");
    return forecastDays;
}

async function refreshForecastCache() {
    try {
        forecastCache = { data: await fetchForecastData(), timestamp: Date.now() };
        console.log("Forecast cache refreshed.");
    } catch (error) {
        console.error('Error refreshing forecast cache:', error.message);
    }
}

// Existing /api/forecast endpoint — serves from cache, refreshed on an interval
app.get('/api/forecast', async (req, res) => {
    console.log("Received request for 10-day Google Weather forecast...");

    if (forecastCache.data && (Date.now() - forecastCache.timestamp) < FORECAST_CACHE_DURATION) {
        console.log("Returning cached forecast data.");
        return res.json(forecastCache.data);
    }

    try {
        await refreshForecastCache();
        if (!forecastCache.data) throw new Error('No forecast data available.');
        res.json(forecastCache.data);
    } catch (error) {
        console.error('Error in Google API processing:', error.message);
        res.status(500).json({ error: 'Failed to fetch or process forecast data.' });
    }
});

// --- RIVER GAUGES ENDPOINT ---




// --- RIVER GAUGE FORECAST ENDPOINT ---
let riverGaugeForecastCache = { data: null, timestamp: 0 };
const GAUGE_FORECAST_CACHE_DURATION = 30 * 60 * 1000; // 30 minutes — governs background refresh only, not availability
const riverGaugeForecastCachePath = path.join(reportsPath, 'river-gauge-forecast-cache.json');
let riverGaugeForecastLastError = null;
let riverGaugeForecastInFlight = null;

// Helper: delay function for throttling
const delay = (ms) => new Promise(resolve => setTimeout(resolve, ms));

// Helper: fetch with retry, throttle, and an abort timeout (NOAA can hang far past undici's default)
async function fetchWithRetry(url, options = {}, retries = 2, timeoutMs) {
    for (let i = 0; i <= retries; i++) {
        let timeoutId;
        try {
            let signal = options.signal;
            if (timeoutMs) {
                const controller = new AbortController();
                timeoutId = setTimeout(() => controller.abort(), timeoutMs);
                signal = controller.signal;
            }
            const response = await fetch(url, { ...options, signal });
            if (response.ok) return response;
            if (response.status === 429 && i < retries) {
                console.log(`Rate limited, waiting before retry ${i + 1}...`);
                await delay(2000 * (i + 1));
                continue;
            }
            return response;
        } catch (err) {
            if (i === retries) throw err;
            await delay(1000);
        } finally {
            if (timeoutId) clearTimeout(timeoutId);
        }
    }
}

// Keep every river forecast issuance (added Nov 2026). The cache above is overwritten on each refresh, so
// without this FLAI could not say what was forecast at a past time. One file per gauge and issuance:
// reports/river-forecast-history/<LID>/<issuedTime>.json, written once (a repeat of the same issuance is skipped).
const riverForecastHistoryPath = path.join(reportsPath, 'river-forecast-history');

async function saveRiverForecastHistory(results) {
    let saved = 0;
    for (const r of results) {
        const fc = r?.stageflow?.forecast;
        if (!fc?.issuedTime || !(fc.data?.length > 0) || !r.gauge?.lid) continue;
        const dir = path.join(riverForecastHistoryPath, r.gauge.lid);
        const file = path.join(dir, fc.issuedTime.replace(/:/g, '') + '.json');
        try {
            await fs.mkdir(dir, { recursive: true });
            await fs.writeFile(file, JSON.stringify({
                lid: r.gauge.lid,
                usgsId: r.gauge.usgsId || null,
                retrievedTime: new Date().toISOString(),
                issuedTime: fc.issuedTime,
                primaryName: fc.primaryName, primaryUnits: fc.primaryUnits,
                secondaryName: fc.secondaryName, secondaryUnits: fc.secondaryUnits,
                data: fc.data
            }), { flag: 'wx' });   // 'wx' fails if the file exists, so each issuance is stored once
            saved++;
        } catch (err) {
            if (err.code !== 'EEXIST') console.error('Failed to save forecast history for ' + r.gauge.lid + ':', err.message);
        }
    }
    if (saved) console.log('Saved ' + saved + ' new river forecast issuance(s) to history.');
}

async function loadRiverGaugeForecastCacheFromDisk() {
    try {
        const raw = await fs.readFile(riverGaugeForecastCachePath, 'utf-8');
        const parsed = JSON.parse(raw);
        if (parsed?.data) {
            riverGaugeForecastCache = { data: parsed.data, timestamp: parsed.timestamp || 0 };
            console.log('Loaded persisted river gauge forecast cache from disk (stale is fine).');
        }
    } catch (err) {
        if (err.code !== 'ENOENT') {
            console.error('Failed to load persisted river gauge forecast cache:', err.message);
        }
    }
}

async function refreshRiverGaugeForecastCache() {
    if (riverGaugeForecastInFlight) return riverGaugeForecastInFlight;

    riverGaugeForecastInFlight = (async () => {
    console.log("Refreshing NOAA river gauge forecast cache...");

    const requestHeaders = {
        'Accept': 'application/json',
        'User-Agent': 'AlabamaFloodMap/1.0 (Educational Project)'
    };

    try {
        // Step 1: Fetch ALL Alabama gauges
        console.log("Fetching all Alabama gauges...");
        const listResponse = await fetchWithRetry(
            'https://api.water.noaa.gov/nwps/v1/gauges?state=AL',
            { headers: requestHeaders },
            2,
            90000
        );

        if (!listResponse.ok) {
            throw new Error(`NOAA API error: ${listResponse.statusText}`);
        }

        const listData = await listResponse.json();
        // Filter for Alabama gauges with coordinates and forecast capability
        // Filter by state.abbreviation === 'AL' and check for forecast PEDTS code
        const alabamaGauges = (listData.gauges || []).filter(g =>
            g.state?.abbreviation === 'AL' &&
            g.latitude &&
            g.longitude &&
            g.lid &&
            g.pedts?.forecast // Has forecast capability
        );
        console.log(`Found ${alabamaGauges.length} Alabama gauges with forecast capability`);

        // Step 2: Fetch stageflow data for each gauge with throttling
        const BATCH_SIZE = 10;
        const BATCH_DELAY = 500; // ms between batches
        const stageflowResults = [];

        for (let i = 0; i < alabamaGauges.length; i += BATCH_SIZE) {
            const batch = alabamaGauges.slice(i, i + BATCH_SIZE);
            console.log(`Fetching stageflow batch ${Math.floor(i / BATCH_SIZE) + 1}/${Math.ceil(alabamaGauges.length / BATCH_SIZE)}...`);

            const batchPromises = batch.map(async (gauge) => {
                try {
                    const sfResponse = await fetchWithRetry(
                        `https://api.water.noaa.gov/nwps/v1/gauges/${gauge.lid}/stageflow`,
                        { headers: requestHeaders },
                        2,
                        30000
                    );
                    if (!sfResponse.ok) return null;
                    const sfData = await sfResponse.json();
                    return { gauge, stageflow: sfData };
                } catch (err) {
                    console.log(`Failed to fetch stageflow for ${gauge.lid}: ${err.message}`);
                    return null;
                }
            });

            const batchResults = await Promise.all(batchPromises);
            stageflowResults.push(...batchResults);

            // Delay between batches to avoid rate limiting
            if (i + BATCH_SIZE < alabamaGauges.length) {
                await delay(BATCH_DELAY);
            }
        }

        // Filter for gauges with valid data (forecast OR observed)
        const validResults = stageflowResults.filter(r => {
            if (!r) return false;
            const hasForecast = r.stageflow?.forecast?.data?.length > 0;
            const hasObserved = r.stageflow?.observed?.data?.length > 0;
            return hasForecast || hasObserved;
        });
        console.log(`Got stageflow data for ${validResults.length} gauges`);
        await saveRiverForecastHistory(validResults);

        // Step 3: Process into 3 daily GeoJSONs (Today, Tomorrow, Day After Tomorrow)
        const forecastDays = [];
        const dayLabels = ['Today', 'Tomorrow', 'Day After Tomorrow'];

        for (let dayIndex = 0; dayIndex < 3; dayIndex++) {
            const targetDate = new Date();
            targetDate.setDate(targetDate.getDate() + dayIndex);
            const dayStart = new Date(targetDate.setHours(0, 0, 0, 0)).getTime();
            const dayEnd = dayStart + 24 * 60 * 60 * 1000;
            const targetNoon = dayStart + 12 * 60 * 60 * 1000; // ~12:00 PM
            const targetDateStr = new Date(dayStart).toISOString().split('T')[0];

            const features = validResults.map(({ gauge, stageflow }) => {
                const forecastData = stageflow.forecast?.data || [];
                const observedData = stageflow.observed?.data || [];
                const floodCategories = stageflow.flood?.categories || gauge.flood?.categories || {};
                const floodStage = floodCategories.minor?.stage > 0 ? floodCategories.minor.stage : null;
                const actionStage = floodCategories.action?.stage > 0 ? floodCategories.action.stage : null;
                const moderateStage = floodCategories.moderate?.stage > 0 ? floodCategories.moderate.stage : null;
                const majorStage = floodCategories.major?.stage > 0 ? floodCategories.major.stage : null;
                const primaryUnit = stageflow.forecast?.primaryUnits || stageflow.observed?.primaryUnits || 'ft';
                const secondaryUnit = stageflow.forecast?.secondaryUnits || stageflow.observed?.secondaryUnits || 'cfs';

                // Find the data point closest to noon for this day
                let bestPoint = null;
                let bestTimeDiff = Infinity;
                let dataSource = 'none';

                // First try forecast data
                for (const point of forecastData) {
                    const pointTime = new Date(point.validTime).getTime();
                    if (pointTime >= dayStart && pointTime < dayEnd) {
                        const timeDiff = Math.abs(pointTime - targetNoon);
                        if (timeDiff < bestTimeDiff) {
                            bestTimeDiff = timeDiff;
                            bestPoint = point;
                            dataSource = 'forecast';
                        }
                    }
                }

                // If no forecast, use observed for today only
                if (!bestPoint && dayIndex === 0) {
                    for (const point of observedData) {
                        const pointTime = new Date(point.validTime).getTime();
                        if (pointTime >= dayStart && pointTime < dayEnd) {
                            const timeDiff = Math.abs(pointTime - targetNoon);
                            if (timeDiff < bestTimeDiff) {
                                bestTimeDiff = timeDiff;
                                bestPoint = point;
                                dataSource = 'observed';
                            }
                        }
                    }
                }

                // If still no data for this day, skip
                if (!bestPoint) return null;

                const primaryValue = bestPoint.primary;
                const secondaryValue = bestPoint.secondary;

                // Determine flood status based on primary value (stage)
                let status = 'normal';
                if (primaryValue !== null && primaryValue !== undefined) {
                    if (majorStage && primaryValue >= majorStage) {
                        status = 'major-flood';
                    } else if (moderateStage && primaryValue >= moderateStage) {
                        status = 'moderate-flood';
                    } else if (floodStage && primaryValue >= floodStage) {
                        status = 'minor-flood';
                    } else if (actionStage && primaryValue >= actionStage) {
                        status = 'action';
                    } else if (floodStage && primaryValue >= floodStage * 0.85) {
                        status = 'near-flood';
                    }
                }

                return {
                    type: 'Feature',
                    geometry: {
                        type: 'Point',
                        coordinates: [gauge.longitude, gauge.latitude]
                    },
                    properties: {
                        siteName: gauge.name || 'Unknown',
                        lid: gauge.lid,
                        primaryValue: primaryValue,
                        primaryUnit: primaryUnit,
                        secondaryValue: secondaryValue,
                        secondaryUnit: secondaryUnit,
                        floodStage: floodStage,
                        actionStage: actionStage,
                        moderateStage: moderateStage,
                        majorStage: majorStage,
                        status: status,
                        dataSource: dataSource,
                        validTime: bestPoint.validTime,
                        dayIndex: dayIndex,
                        dayLabel: dayLabels[dayIndex]
                    }
                };
            }).filter(f => f !== null);

            forecastDays.push({
                type: 'FeatureCollection',
                features: features,
                metadata: {
                    dayIndex: dayIndex,
                    dayLabel: dayLabels[dayIndex],
                    date: targetDateStr
                }
            });
        }

        console.log(`Successfully processed forecasts into 3 daily GeoJSONs.`);
        for (let i = 0; i < forecastDays.length; i++) {
            console.log(`  ${dayLabels[i]}: ${forecastDays[i].features.length} gauges`);
        }

        // Cache the result (in memory + on disk, so a restart serves instantly)
        riverGaugeForecastCache = { data: forecastDays, timestamp: Date.now() };
        riverGaugeForecastLastError = null;

        try {
            await fs.mkdir(reportsPath, { recursive: true });
            await fs.writeFile(riverGaugeForecastCachePath, JSON.stringify(riverGaugeForecastCache), 'utf-8');
        } catch (writeErr) {
            console.error('Failed to persist river gauge forecast cache:', writeErr.message);
        }

        console.log('River gauge forecast cache refreshed.');
    } catch (error) {
        // Never clear existing cache data on a failed refresh — stale beats nothing.
        riverGaugeForecastLastError = error.message;
        console.error('Error refreshing river gauge forecast cache:', error.message);
    } finally {
        riverGaugeForecastInFlight = null;
    }
    })();

    return riverGaugeForecastInFlight;
}

app.get('/api/river-gauge-forecast', async (req, res) => {
    if (riverGaugeForecastCache.data) {
        const ageSeconds = Math.round((Date.now() - riverGaugeForecastCache.timestamp) / 1000);
        res.setHeader('X-Cache-Age', String(ageSeconds));
        return res.json(riverGaugeForecastCache.data);
    }

    if (riverGaugeForecastInFlight) {
        return res.status(202).json({ status: 'warming' });
    }

    res.status(503).json({
        error: 'Failed to fetch river gauge forecast data.',
        lastError: riverGaugeForecastLastError || 'Not yet fetched.'
    });
});

// --- LIGHTWEIGHT MAP ACTION ENDPOINT ---
app.post('/api/chat/map-action', async (req, res) => {
    const userQuery = req.body.query;
    if (!userQuery) {
        return res.status(400).json({ error: 'Query is required.' });
    }

    const openaiKey = process.env.OPENAI_API_KEY;
    if (!openaiKey) {
        return res.status(500).json({ action: 'not_map_action' });
    }

    const systemPrompt = `You are a map assistant that classifies user queries. You control a map with these data layers:

1. **Precipitation History** – monthly county-level precipitation for Alabama. Parameters: year (2020-2025), month (1-12).

Respond with JSON only (no markdown). Rules:
- If the user wants to see precipitation and provides both year AND month, respond:
  {"action":"show_precipitation","params":{"year":<int>,"month":<int>},"message":"Showing precipitation history for <Month> <Year> on the map."}
- If the user wants precipitation but is missing year or month, respond:
  {"action":"ask_user","message":"I can show you precipitation history! Available years: 2020–2025, months: January–December. Which year and month would you like to see?"}
- If year is outside 2020-2025, respond:
  {"action":"ask_user","message":"Precipitation data is only available for 2020–2025. Please choose a year in that range."}
- If the query is NOT about controlling a map layer, respond:
  {"action":"not_map_action"}`;

    try {
        const response = await fetch('https://api.openai.com/v1/chat/completions', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authorization': `Bearer ${openaiKey}`,
            },
            body: JSON.stringify({
                model: 'gpt-4o-mini',
                messages: [
                    { role: 'system', content: systemPrompt },
                    { role: 'user', content: userQuery },
                ],
                temperature: 0,
                max_tokens: 200,
                response_format: { type: 'json_object' },
            }),
        });

        if (!response.ok) {
            console.error('OpenAI API error:', response.status);
            return res.json({ action: 'not_map_action' });
        }

        const data = await response.json();
        const content = data.choices?.[0]?.message?.content?.trim();
        if (!content) return res.json({ action: 'not_map_action' });

        const parsed = JSON.parse(content);

        // Validate params for show_precipitation
        if (parsed.action === 'show_precipitation' && parsed.params) {
            const { year, month } = parsed.params;
            if (!year || !month || year < 2020 || year > 2025 || month < 1 || month > 12) {
                return res.json({ action: 'ask_user', message: 'Please specify a valid year (2020–2025) and month (January–December).' });
            }
        }

        return res.json(parsed);
    } catch (err) {
        console.error('Map action endpoint error:', err.message);
        return res.json({ action: 'not_map_action' });
    }
});

// --- KNOWLEDGE GRAPH CONTEXT (used by RiskScribe's Data step) ---
app.post('/api/kg-context', (req, res) => {
    const query = req.body?.query;
    if (!query) return res.status(400).json({ error: 'Query is required.' });
    const scriptDirectory = path.resolve('AI_assistance_map');
    const py = spawn(path.resolve('.venv', 'bin', 'python3'), ['kg/kg_context_cli.py'], { cwd: scriptDirectory });
    let out = '', err = '';
    py.stdout.on('data', d => { out += d; });
    py.stderr.on('data', d => { err += d; });
    py.on('error', e => res.status(500).json({ error: e.message }));
    py.on('close', code => {
        if (res.headersSent) return;
        try {
            const json = JSON.parse(out.trim());
            return res.status(code === 0 ? 200 : 500).json(json);
        } catch {
            return res.status(500).json({ error: 'kg-context failed', details: err.slice(-2000) });
        }
    });
    py.stdin.end(query);
});

// --- NEW CHAT ENDPOINT ---
// --- NEW CHAT ENDPOINT (Server-Sent Events) ---
app.post('/api/chat', (req, res) => {
    const userQuery = req.body.query;

    if (!userQuery) {
        return res.status(400).json({ error: 'Query is required in the request body.' });
    }
    // Setup SSE headers
    res.writeHead(200, {
        'Content-Type': 'text/event-stream',
        'Cache-Control': 'no-cache',
        'Connection': 'keep-alive',
    });

    // Helper to send SSE events
    const sendEvent = (event, data) => {
        res.write(`event: ${event}\n`);
        res.write(`data: ${JSON.stringify(data)}\n\n`);
    };

    // Send immediate Keep-Alive / Start event
    sendEvent('log', { message: 'Initializing analysis engine...' });

    const scriptDirectory = path.resolve('AI_assistance_map');
    const scriptPath = path.resolve(scriptDirectory, 'get_flood_context.py');
    // Adjust python path if needed (e.g., check both location or use env var)
    const pythonExecutable = path.resolve('.venv', 'bin', 'python3');

    console.log(`Executing: ${pythonExecutable} ${scriptPath}`);

    // Debug: Check if python executable exists
    fs.access(pythonExecutable).catch(err => {
        console.error(`Error accessing python executable at ${pythonExecutable}:`, err);
        sendEvent('error', { error: 'Python executable not found', details: err.message });
        res.end();
        return;
    });

    const pythonProcess = spawn(pythonExecutable, [scriptPath, '--format', 'json'], {
        cwd: scriptDirectory
    });

    let scriptOutput = '';
    let scriptErrorBuffer = '';

    req.on('close', () => {
        console.log('Client closed connection. (DEBUG: NOT killing process to see if it finishes)');
        // pythonProcess.kill(); 
    });

    pythonProcess.stdin.write(userQuery);
    pythonProcess.stdin.end();

    pythonProcess.stdout.on('data', (data) => {
        scriptOutput += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
        const text = data.toString();
        const lines = text.split('\n');
        lines.forEach(line => {
            if (line.trim()) {
                console.log(`[Python Log]: ${line.trim()}`);
                sendEvent('log', { message: line });
            }
        });
        scriptErrorBuffer += text;
    });

    pythonProcess.on('close', (code, signal) => {
        console.log(`Python script exited with code ${code} and signal ${signal}`);

        if (code !== 0) {
            console.error(`Python script failed.`);
            const combinedError = `Exit Code: ${code}\nSignal: ${signal}\nStderr: ${scriptErrorBuffer || '(empty)'}\nStdout: ${scriptOutput || '(empty)'}`;
            sendEvent('error', {
                error: 'Failed to process query.',
                details: combinedError
            });
            res.end();
            return;
        }

        try {
            const trimmedOutput = scriptOutput.trim();
            if (!trimmedOutput) {
                throw new Error("Empty output from script");
            }
            const result = JSON.parse(trimmedOutput);

            // Send final result
            sendEvent('result', result);
            res.end();

        } catch (err) {
            console.error('Error parsing output:', err);
            sendEvent('error', {
                error: 'Failed to parse script output.',
                details: err.message
            });
            res.end();
        }
    });

    pythonProcess.on('error', (err) => {
        console.error('Failed to spawn python:', err);
        sendEvent('error', { error: 'Failed to start script.', details: err.message });
        res.end();
    });


});
// --- END NEW CHAT ENDPOINT ---

// --- NOAA FLOOD STATUS ENDPOINT ---
app.get('/api/noaa-flood', (req, res) => {
    console.log("Received request for NOAA flood status data...");

    const scriptDirectory = path.resolve('AI_assistance_map');
    const scriptPath = path.resolve(scriptDirectory, 'get_alabama_flood_status.py');
    const pythonExecutable = path.resolve('.venv', 'bin', 'python3');

    const pythonProcess = spawn(pythonExecutable, [scriptPath, '--json'], {
        cwd: scriptDirectory
    });

    let scriptOutput = '';
    let scriptErrorBuffer = '';

    pythonProcess.stdout.on('data', (data) => {
        scriptOutput += data.toString();
    });

    pythonProcess.stderr.on('data', (data) => {
        scriptErrorBuffer += data.toString();
    });

    pythonProcess.on('close', (code) => {
        if (code !== 0) {
            console.error(`Python script failed with code ${code}. Stderr: ${scriptErrorBuffer}`);
            return res.status(500).json({ error: 'Failed to fetch NOAA flood status.' });
        }

        try {
            const trimmedOutput = scriptOutput.trim();
            if (!trimmedOutput) {
                throw new Error("Empty output from NOAA flood script");
            }
            const result = JSON.parse(trimmedOutput);
            res.json(result);
        } catch (err) {
            console.error('Error parsing NOAA flood status output:', err);
            res.status(500).json({ error: 'Failed to parse NOAA flood status.' });
        }
    });

    pythonProcess.on('error', (err) => {
        console.error('Failed to spawn python for NOAA flood status:', err);
        res.status(500).json({ error: 'Failed to start NOAA flood status script.' });
    });
});
// --- END NOAA FLOOD STATUS ENDPOINT ---

await loadRiverGaugeForecastCacheFromDisk(); // stale is fine — serves instantly on restart

app.listen(port, () => {
    console.log(`Server running at http://localhost:${port}`);
    refreshForecastCache(); // warm the precipitation-prediction cache immediately
    setInterval(refreshForecastCache, FORECAST_CACHE_DURATION);
    refreshRiverGaugeForecastCache(); // warm the river-gauge-forecast cache immediately (don't await)
    setInterval(refreshRiverGaugeForecastCache, GAUGE_FORECAST_CACHE_DURATION);
});