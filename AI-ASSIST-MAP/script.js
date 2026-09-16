// Your Mapbox public access token
mapboxgl.accessToken = 'pk.eyJ1IjoibWJhaXpoYWt5cCIsImEiOiJjbWdndndyMzkwbmFqMmtxNnQ3djdjdnV2In0.EHvEVkrhFwZWmZbLsT8b3g';

// --- CONFIGURATION ---
const months = ['january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october', 'november', 'december'];
const years = [2020, 2021, 2022, 2023, 2024, 2025];
const dayLabels = ['Today', 'Tomorrow', '+2 Days', '+3 Days', '+4 Days', '+5 Days', '+6 Days', '+7 Days', '+8 Days', '+9 Days'];
const gaugeForecastDayLabels = ['Today', 'Tomorrow', 'Day After Tomorrow'];
const INITIAL_VIEW_STATE = { center: [-86.9, 32.8], zoom: 6.5 };
const MAP_BG_COLOR = '#e2e8f0';
const FLOOD_COLORS = { river: '#319795', flash: '#dd6b20' };
const SVI_DATA = {
    'RPL_THEMES_state': { title: 'Overall SVI' },
    'RPL_THEME1_state': {
        title: 'Socioeconomic',
        factors: { 'EPL_POV150_state': 'Poverty', 'EPL_UNEMP_state': 'Unemployment', 'EPL_HBURD_state': 'Housing Cost Burden', 'EPL_NOHSDP_state': 'No High School Diploma', 'EPL_UNINSUR_state': 'No Health Insurance' }
    },
    'RPL_THEME2_state': {
        title: 'Household Composition',
        factors: { 'EPL_AGE65_state': 'Aged 65 or Older', 'EPL_AGE17_state': 'Aged 17 or Younger', 'EPL_DISABL_state': 'Disability', 'EPL_SNGPNT_state': 'Single-Parent Households', 'EPL_LIMENG_state': 'Limited English' }
    },
    'RPL_THEME3_state': {
        title: 'Minority Status',
        factors: { 'EPL_MINRTY_state': 'Racial & Ethnic Minorities' }
    },
    'RPL_THEME4_state': {
        title: 'Housing & Transportation',
        factors: { 'EPL_MUNIT_state': 'Multi-Unit Structures', 'EPL_MOBILE_state': 'Mobile Homes', 'EPL_CROWD_state': 'Crowding', 'EPL_NOVEH_state': 'No Vehicle', 'EPL_GROUPQ_state': 'Group Quarters' }
    }
};
let forecastData = [];
let allCountyGeometries = [];
let lastHighlightedData = null;
let riverGaugeHistoryData = null;
let riverGaugeForecastData = [];
let noaaFloodData = null; // New variable to store NOAA flood data

// --- CRITICAL INFRASTRUCTURE CONFIG ---
const INFRA_LAYERS = {
    'infra-fire': { url: 'infra-data/alabama_fire_ems.geojson', color: '#e74c3c', radius: 5, label: 'Fire/EMS' },
    'infra-hospital': { url: 'infra-data/alabama_hospitals.geojson', color: '#e91e63', radius: 6, label: 'Hospital' },
    'infra-police': { url: 'infra-data/alabama_police.geojson', color: '#3f51b5', radius: 5, label: 'Police' },
    'infra-school-public': { url: 'infra-data/alabama_public_schools.geojson', color: '#f1c40f', radius: 4, label: 'Public School' },
    'infra-school-private': { url: 'infra-data/alabama_private_school.geojson', color: '#f39c12', radius: 4, label: 'Private School' },
    'infra-college': { url: 'infra-data/alabama_colleges.geojson', color: '#8e44ad', radius: 6, label: 'College' },
    'infra-shelter': { url: 'infra-data/alabama_shelter.geojson', color: '#9c27b0', radius: 5, label: 'Shelter' }
};

// --- MAP INITIALIZATION ---
const map = new mapboxgl.Map({
    container: 'map', style: 'mapbox://styles/mapbox/light-v11',
    center: INITIAL_VIEW_STATE.center, zoom: INITIAL_VIEW_STATE.zoom
});

// --- DATA FETCHING ---


async function fetchRiverGaugeHistoryData(year = 2020) {
    try {
        const response = await fetch(`river-gauge-data/River_Gauge_${year}.geojson`);
        if (!response.ok) throw new Error(`Network response was not ok: ${response.statusText}`);

        riverGaugeHistoryData = await response.json();
        console.log(`Loaded ${riverGaugeHistoryData.features.length} river gauge history sites for ${year}.`);

        if (map.isStyleLoaded() && map.getSource('river-gauge-history-data')) {
            map.getSource('river-gauge-history-data').setData(riverGaugeHistoryData);
        }
    } catch (error) {
        console.error("Failed to load river gauge history data:", error);
    }
}

async function fetchRiverGaugeForecastData(attempt = 0) {
    const MAX_RETRIES = 60; // 60 * 10s = 10 min
    const legend = document.getElementById('gauge-forecast-legend');
    const setGaugeForecastStatus = (text) => {
        if (!legend) return;
        let el = document.getElementById('gauge-forecast-status');
        if (text) {
            if (!el) {
                el = document.createElement('div');
                el.id = 'gauge-forecast-status';
                el.style.cssText = 'font-size:0.8em;color:#666;margin-top:4px;';
                legend.appendChild(el);
            }
            el.textContent = text;
        } else if (el) {
            el.remove();
        }
    };

    try {
        const response = await fetch((window.MAP_API_BASE || '') + '/api/river-gauge-forecast');

        if (response.status === 202) {
            setGaugeForecastStatus('Loading NOAA gauge forecasts…');
            if (attempt < MAX_RETRIES) {
                setTimeout(() => fetchRiverGaugeForecastData(attempt + 1), 10000);
            } else {
                console.error('Timed out waiting for river gauge forecast data.');
                setGaugeForecastStatus('NOAA gauge feed unavailable');
            }
            return;
        }

        if (response.status === 503) {
            const body = await response.json().catch(() => ({}));
            console.error('River gauge forecast unavailable:', body.error || response.statusText, body.lastError || '');
            setGaugeForecastStatus('NOAA gauge feed unavailable');
            return;
        }

        if (!response.ok) throw new Error(`Network response was not ok: ${response.statusText}`);

        riverGaugeForecastData = await response.json();
        console.log(`Fetched river gauge forecasts for ${riverGaugeForecastData.length} days.`);
        setGaugeForecastStatus(null);

        if (map.getSource('river-gauge-forecast-data') && riverGaugeForecastData.length > 0) {
            map.getSource('river-gauge-forecast-data').setData(riverGaugeForecastData[0]);
        }
    } catch (error) {
        console.error("Failed to fetch river gauge forecast data:", error);
        setGaugeForecastStatus('NOAA gauge feed unavailable');
    }
}

async function fetchNoaaFloodData() {
    try {
        const response = await fetch((window.MAP_API_BASE || '') + '/api/noaa-flood');
        if (!response.ok) throw new Error(`Network response was not ok: ${response.statusText}`);

        noaaFloodData = await response.json();
        const polysCount = noaaFloodData.inundation_polygons.features.length;
        const reachesCount = noaaFloodData.at_risk_reaches.features.length;
        console.log(`Fetched NOAA flood data. Inundation: ${polysCount}, At-Risk: ${reachesCount}`);

        if (map.isStyleLoaded()) {
            if (map.getSource('noaa-inundation-data')) {
                map.getSource('noaa-inundation-data').setData(noaaFloodData.inundation_polygons);
            }
            if (map.getSource('noaa-at-risk-reaches-data')) {
                map.getSource('noaa-at-risk-reaches-data').setData(noaaFloodData.at_risk_reaches);
            }
        }

        updateFloodLayersVisibility(); // Refresh visibility in case tab is already open

        const badge = document.getElementById('noaa-status-badge');
        if (badge) {
            if (polysCount === 0 && reachesCount === 0) {
                badge.textContent = '(No Flood Inundation)';
                badge.style.color = '#16a34a'; // Green for normal
            } else {
                badge.textContent = `(${polysCount} Areas, ${reachesCount} At Risk)`;
                badge.style.color = '#dc2626'; // Red
            }
        }

    } catch (error) {
        console.error("Failed to fetch NOAA flood data:", error);
        const badge = document.getElementById('noaa-status-badge');
        if (badge) {
            badge.textContent = "(Error loading data)";
            badge.style.color = '#dc2626';
        }
    }
}

// Merge forecast API results onto county geometries so fills align with borders
function mergeForecastOntoCounties(forecastDaysRaw, countyFeatures) {
    return forecastDaysRaw.map(dayGeo => {
        // Build lookup: FIPS -> predicted value
        const lookup = {};
        for (const f of dayGeo.features) {
            const fips = (f.properties.fips_code || '').replace('FIPS:', '');
            lookup[fips] = f.properties.predicted_precipitation_inches || 0;
        }
        return {
            type: 'FeatureCollection',
            features: countyFeatures.map(county => ({
                type: 'Feature',
                geometry: county.geometry,
                properties: {
                    ...county.properties,
                    predicted_precipitation_inches: lookup[county.properties.FIPS] || 0
                }
            }))
        };
    });
}

async function fetchForecastData() {
    try {
        const [response, countyFeatures] = await Promise.all([
            fetch((window.MAP_API_BASE || '') + '/api/forecast'),
            getCountyGeometry()
        ]);
        if (!response.ok) throw new Error(`Network response was not ok: ${response.statusText}`);

        const rawForecast = await response.json();
        forecastData = mergeForecastOntoCounties(rawForecast, countyFeatures);

        // Called from map.on('load'); the style is usable here. Do NOT gate on isStyleLoaded():
        // with the cached endpoint the fetch resolves while tile sources are still loading,
        // isStyleLoaded() is false, and the layer was silently never added.
        if (!map.getSource('forecast-data')) {
            map.addSource('forecast-data', { type: 'geojson', data: forecastData[0] });
            map.addLayer({
                id: 'forecast-layer',
                type: 'fill',
                source: 'forecast-data',
                paint: {
                    // Stretched at the low end: a typical 24 h county total is 0–0.3 in, which the old
                    // ramp painted near-white and made the layer look empty.
                    'fill-color': ['interpolate', ['linear'], ['coalesce', ['get', 'predicted_precipitation_inches'], 0],
                        0, '#deebf7',
                        0.05, '#c6dbef',
                        0.1, '#9ecae1',
                        0.25, '#6baed6',
                        0.5, '#4292c6',
                        1, '#2171b5',
                        2, '#08519c',
                        4, '#08306b'
                    ],
                    'fill-opacity': 0.8,
                    'fill-outline-color': 'rgba(33, 113, 181, 0.6)'
                },
                layout: { 'visibility': 'none' }
            }, 'river-flood-layer');

            // Set up listeners again to include the new forecast layer
            setupInteractionListeners();
            updateMapState(); // apply the currently selected category (user may have clicked before the layer existed)
        }
    } catch (error) {
        console.error("Failed to fetch forecast data:", error);
        alert("Could not load forecast data. Is the local server running?");
    }
}

// Cache for county geometry used by precipitation layer
let _countyGeoPromise = null;
function getCountyGeometry() {
    if (allCountyGeometries && allCountyGeometries.length > 0) {
        return Promise.resolve(allCountyGeometries);
    }
    if (!_countyGeoPromise) {
        _countyGeoPromise = fetch('svi-data/alabama_svi_tracts_master.geojson')
            .then(r => r.json())
            .then(geo => geo.features);
    }
    return _countyGeoPromise;
}

// Merge precipitation values onto county geometries so fills align with borders
async function loadPrecipitationData(year, month) {
    try {
        const [precipResp, countyFeatures] = await Promise.all([
            fetch(`precipitation-data/${year}/${month}.geojson`).then(r => r.json()),
            getCountyGeometry()
        ]);
        // Build lookup: FIPS -> precipitation value
        const lookup = {};
        for (const f of precipResp.features) {
            const fips = (f.properties.fips_code || '').replace('FIPS:', '');
            lookup[fips] = f.properties.total_precipitation_inches || 0;
        }
        const merged = {
            type: 'FeatureCollection',
            features: countyFeatures.map(county => ({
                type: 'Feature',
                geometry: county.geometry,
                properties: {
                    ...county.properties,
                    total_precipitation_inches: lookup[county.properties.FIPS] || 0
                }
            }))
        };
        if (map.getSource('precipitation-data')) {
            map.getSource('precipitation-data').setData(merged);
        }
    } catch (err) {
        console.error('Error loading precipitation data:', err);
    }
}

// --- MAP LAYERS & SOURCES ---
function addSourcesAndLayers() {
    if (map.getLayer('background-tint')) return;

    map.addLayer({ id: 'background-tint', type: 'background', paint: { 'background-color': MAP_BG_COLOR, 'background-opacity': 0.7 } }, 'land-structure-line');

    map.addSource('precipitation-data', { type: 'geojson', data: { type: 'FeatureCollection', features: [] } });
    map.addLayer({ id: 'precipitation-layer', type: 'fill', source: 'precipitation-data', paint: { 'fill-color': ['interpolate', ['linear'], ['coalesce', ['get', 'total_precipitation_inches'], 0], 0, '#ffffcc', 2, '#c7e9b4', 5, '#7fcdbb', 8, '#41b6c4', 12, '#2c7fb8', 20, '#253494'], 'fill-opacity': 0.7, 'fill-outline-color': 'transparent' }, layout: { visibility: 'none' } });

    map.addSource('svi-data', { type: 'geojson', data: 'svi-data/alabama_svi_tracts_master.geojson' });
    map.addLayer({ id: 'svi-layer', type: 'fill', source: 'svi-data', paint: { 'fill-color': ['interpolate', ['linear'], ['coalesce', ['get', 'RPL_THEMES_state'], 0], 0, '#4d9221', 0.5, '#f1b621', 1, '#c51b7d'], 'fill-opacity': 0.75, 'fill-outline-color': MAP_BG_COLOR }, layout: { visibility: 'none' } });

    map.addSource('river-flood-data', { type: 'geojson', data: `flood-data/river-flood-events/Flood_Events_${years[0]}.geojson` });
    map.addLayer({ id: 'river-flood-layer', type: 'circle', source: 'river-flood-data', paint: { 'circle-radius': 6, 'circle-color': FLOOD_COLORS.river, 'circle-stroke-color': MAP_BG_COLOR, 'circle-stroke-width': 2 }, layout: { visibility: 'none' } });

    map.addSource('flash-flood-data', { type: 'geojson', data: `flood-data/flash-flood-events/AL_Flood_Events_${years[0]}.geojson` });
    map.addLayer({ id: 'flash-flood-layer', type: 'circle', source: 'flash-flood-data', paint: { 'circle-radius': 6, 'circle-color': FLOOD_COLORS.flash, 'circle-stroke-color': MAP_BG_COLOR, 'circle-stroke-width': 2 }, layout: { visibility: 'none' } });

    // NOAA Active Flood Layers
    map.addSource('noaa-inundation-data', { type: 'geojson', data: { type: 'FeatureCollection', features: [] } });
    map.addLayer({
        id: 'noaa-inundation-layer',
        type: 'fill',
        source: 'noaa-inundation-data',
        paint: {
            'fill-color': '#088',
            'fill-opacity': 0.6,
            'fill-outline-color': '#000'
        },
        layout: { visibility: 'none' }
    });

    map.addSource('noaa-at-risk-reaches-data', { type: 'geojson', data: { type: 'FeatureCollection', features: [] } });
    map.addLayer({
        id: 'noaa-at-risk-reaches-layer',
        type: 'line',
        source: 'noaa-at-risk-reaches-data',
        paint: {
            'line-color': ['get', 'color'],
            'line-width': [
                'interpolate', ['linear'], ['zoom'],
                6, 6,
                10, 10
            ]
        },
        layout: { visibility: 'none' }
    });


    map.addSource('landcover-data', { type: 'geojson', data: 'landcover-data/alabama_landcover.geojson' });
    map.addLayer({
        id: 'landcover-layer',
        type: 'fill',
        source: 'landcover-data',
        paint: {
            'fill-color': '#228B22', // Default (will be data-driven)
            'fill-opacity': 0.7,
            'fill-outline-color': '#000'
        },
        layout: { visibility: 'none' }
    });

    map.addSource('elevation-data', { type: 'geojson', data: 'elevation-data/Elevation_per_county.geojson' });
    map.addLayer({
        id: 'elevation-layer',
        type: 'fill',
        source: 'elevation-data',
        paint: {
            'fill-color': [
                'interpolate',
                ['linear'],
                ['coalesce', ['get', '_mean'], 0],
                0, '#f2ebd9',
                100, '#e8d6b3',
                200, '#dcb98a',
                300, '#ce9c62',
                400, '#bc7e3d',
                500, '#a6611a',
                600, '#814404',
                750, '#542800'
            ],
            'fill-opacity': 0.75,
            'fill-outline-color': MAP_BG_COLOR
        },
        layout: { visibility: 'none' }
    });

    // River gauge history layer
    map.addSource('river-gauge-history-data', { type: 'geojson', data: { type: 'FeatureCollection', features: [] } });
    map.addLayer({
        id: 'river-gauge-history-layer',
        type: 'circle',
        source: 'river-gauge-history-data',
        paint: {
            'circle-radius': [
                'interpolate', ['linear'],
                ['coalesce', ['get', 'discharge'], 0],
                0, 5,
                1000, 8,
                10000, 12,
                50000, 16
            ],
            'circle-color': [
                'interpolate', ['linear'],
                ['coalesce', ['get', 'gageHeight'], 0],
                0, '#2ecc71',    // Low - green
                5, '#f1c40f',    // Medium - yellow
                15, '#e74c3c',   // High - red
                30, '#8e44ad'    // Very high - purple
            ],
            'circle-stroke-color': '#fff',
            'circle-stroke-width': 2,
            'circle-opacity': 0.85
        },
        layout: { visibility: 'none' }
    });

    // River gauge forecast layer
    map.addSource('river-gauge-forecast-data', { type: 'geojson', data: { type: 'FeatureCollection', features: [] } });
    map.addLayer({
        id: 'river-gauge-forecast-layer',
        type: 'circle',
        source: 'river-gauge-forecast-data',
        paint: {
            'circle-radius': 8,
            'circle-color': [
                'match', ['get', 'status'],
                'major-flood', '#7b2cbf',    // Dark purple - major flood
                'moderate-flood', '#8e44ad', // Purple - moderate flood
                'minor-flood', '#c0392b',    // Dark red - minor flood
                'near-flood', '#e74c3c',     // Red - near flood
                'action', '#f1c40f',         // Yellow - action stage
                '#2ecc71'                    // Green - normal
            ],
            'circle-stroke-color': '#fff',
            'circle-stroke-width': 2,
            'circle-opacity': 0.9
        },
        layout: { visibility: 'none' }
    });

    map.addSource('all-counties-source', {
        type: 'geojson',
        data: { type: 'FeatureCollection', features: [] } // Start empty
    });

    map.addSource('highlight-county-source', {
        type: 'geojson',
        data: { type: 'FeatureCollection', features: [] } // Start empty
    });

    // --- ADD THE NEW DEFAULT BORDERS LAYER ---
    map.addLayer({
        id: 'all-counties-borders-layer',
        type: 'line',
        source: 'all-counties-source', // Uses the source populated on map load
        paint: {
            'line-color': 'black', // A light-medium gray
            'line-width': 1,
            'line-opacity': 0.5
        },
        layout: {
            'visibility': 'visible' // Visible by default
        }
    });

    map.addLayer({
        id: 'highlight-county-layer-line',
        type: 'line',
        source: 'highlight-county-source',
        paint: {
            'line-color': 'red', // A distinct blue
            'line-width': 5,
            'line-opacity': 0.9
        },
        layout: { 'visibility': 'visible' }
    });

    map.addLayer({
        id: 'county-mask-layer',
        type: 'fill',
        source: 'all-counties-source', // Use the new source
        paint: {
            'fill-color': 'yellow', // Black
            'fill-opacity': 0.2    // 50% opacity. Adjust this value to make it lighter/darker
        },
        filter: ["==", ["get", "COUNTY"], ""], // Show nothing by default
    }, 'highlight-county-layer-line'); // Place mask *under* the blue highlight

    map.addLayer({
        id: 'highlight-county-layer-fill', // <-- NEW CLICK TARGET
        type: 'fill',
        source: 'highlight-county-source', // <-- SAME SOURCE as the line
        paint: {
            'fill-color': '#000', // Color doesn't matter
            'fill-opacity': 0.0      // Totally invisible
        }
    }, 'county-mask-layer');

    // --- 100-YEAR FLOODPLAIN LAYER ---
    map.addSource('floodplain-data', { type: 'geojson', data: 'floodplain-data/alabama_floodplain_100yr.geojson' });
    map.addLayer({
        id: 'floodplain-layer',
        type: 'fill',
        source: 'floodplain-data',
        paint: {
            'fill-color': [
                'match', ['get', 'FLD_ZONE'],
                'AE', '#d7301f',
                'A',  '#fc8d59',
                'VE', '#7f0000',
                'AH', '#fdcc8a',
                'AO', '#fef0d9',
                '#fc8d59'
            ],
            'fill-opacity': 0.55
        },
        layout: { visibility: 'none' }
    });
    map.addLayer({
        id: 'floodplain-outline-layer',
        type: 'line',
        source: 'floodplain-data',
        filter: ['==', ['get', 'ZONE_SUBTY'], 'FLOODWAY'],
        paint: {
            'line-color': '#7f0000',
            'line-width': 1.5,
            'line-dasharray': [3, 2]
        },
        layout: { visibility: 'none' }
    });

    // --- BASE FLOOD ELEVATION LAYER ---
    map.addSource('bfe-data', { type: 'geojson', data: 'bfe-data/alabama_bfe.geojson' });
    map.addLayer({
        id: 'bfe-layer',
        type: 'line',
        source: 'bfe-data',
        paint: {
            'line-color': [
                'interpolate', ['linear'],
                ['coalesce', ['get', 'FLOOD_DEPTH'], 0],
                0, '#ffffb2',
                5, '#fecc5c',
                10, '#fd8d3c',
                20, '#f03b20',
                30, '#bd0026'
            ],
            'line-width': [
                'interpolate', ['linear'], ['zoom'],
                6, 1.5,
                10, 3,
                14, 5
            ],
            'line-opacity': 0.85
        },
        layout: { visibility: 'none' }
    });

    // --- INFRASTRUCTURE LAYERS ---
    Object.keys(INFRA_LAYERS).forEach(layerId => {
        const config = INFRA_LAYERS[layerId];
        map.addSource(layerId + '-source', { type: 'geojson', data: config.url });
        map.addLayer({
            id: layerId + '-layer',
            type: 'circle',
            source: layerId + '-source',
            paint: {
                'circle-radius': config.radius,
                'circle-color': config.color,
                'circle-stroke-color': '#fff',
                'circle-stroke-width': 1,
                'circle-opacity': 0.8
            },
            layout: { visibility: 'none' }
        });
    });
}

// --- Interaction Listeners ---
function setupInteractionListeners() {
    const infraLayers = Object.keys(INFRA_LAYERS).map(k => k + '-layer');
    const clickableLayers = ['precipitation-layer', 'svi-layer', 'river-flood-layer', 'flash-flood-layer', 'forecast-layer', 'river-gauge-history-layer', 'river-gauge-forecast-layer', 'landcover-layer', 'elevation-layer', 'highlight-county-layer-fill', 'noaa-inundation-layer', 'noaa-at-risk-reaches-layer', 'bfe-layer', 'floodplain-layer', ...infraLayers];
    console.log('Clickable layers set:', clickableLayers);
    const popup = new mapboxgl.Popup({ closeButton: false, closeOnClick: false });

    const hoverLayers = {
        'precipitation-layer': (e) => `<strong>${e.features[0].properties.COUNTY || e.features[0].properties.name || 'Unknown'}</strong>`,
        'svi-layer': (e) => {
            const props = e.features[0].properties;
            const themeSelect = document.getElementById('svi-theme-select');
            const factorSelect = document.getElementById('svi-factor-select');
            let propertyToDisplay = themeSelect.value;
            let title = SVI_DATA[propertyToDisplay].title;
            if (SVI_DATA[propertyToDisplay].factors && factorSelect.value !== propertyToDisplay) {
                propertyToDisplay = factorSelect.value;
                title = SVI_DATA[themeSelect.value].factors[propertyToDisplay];
            }
            const value = props[propertyToDisplay] !== null ? props[propertyToDisplay].toFixed(3) : 'No data';
            return `<h3>${props.COUNTY}</h3><p>${title}: <strong>${value}</strong></p>`;
        },
        'forecast-layer': (e) => {
            const props = e.features[0].properties;
            const value = props.predicted_precipitation_inches.toFixed(2);
            return `<h3>${props.COUNTY || props.name || 'Unknown'}</h3><p>Forecast Value: <strong>${value} in</strong></p>`;
        },

        'river-gauge-history-layer': (e) => {
            const props = e.features[0].properties;
            const height = props.gageHeight !== null ? `${props.gageHeight.toFixed(2)} ${props.gageHeightUnit}` : 'N/A';
            const flow = props.discharge !== null ? `${props.discharge.toLocaleString()} ${props.dischargeUnit}` : 'N/A';
            return `<strong>${props.siteName}</strong><br>Year: ${props.year}<br>Avg. Water Level: ${height}<br>Avg. Flow Rate: ${flow}`;
        },
        'river-gauge-forecast-layer': (e) => {
            const props = e.features[0].properties;
            const stageValue = props.primaryValue !== null ? `${props.primaryValue.toFixed(2)} ${props.primaryUnit}` : 'N/A';
            const flowValue = props.secondaryValue !== null ? `${props.secondaryValue.toLocaleString()} ${props.secondaryUnit}` : 'N/A';
            const statusLabels = { 'major-flood': 'MAJOR FLOOD', 'moderate-flood': 'MODERATE FLOOD', 'minor-flood': 'MINOR FLOOD', 'near-flood': 'Near Flood', 'action': 'Action Stage', 'normal': 'Normal' };
            const dataType = props.dataSource === 'forecast' ? 'Forecast' : 'Observed';
            return `<strong>${props.siteName}</strong><br>Stage: ${stageValue}<br>Flow: ${flowValue}<br>${dataType} | ${statusLabels[props.status] || 'Normal'}`;
        },
        'landcover-layer': (e) => {
            const props = e.features[0].properties;
            const lcType = document.querySelector('input[name="landcover-type"]:checked').value;
            const lcPerc = props[`perc_${lcType}`];
            const typeLabel = lcType.charAt(0).toUpperCase() + lcType.slice(1);
            return `<strong>${props.NAME} County</strong><br>${typeLabel}: ${lcPerc ? lcPerc.toFixed(1) : 0}%`;
        },
        'elevation-layer': (e) => {
            const props = e.features[0].properties;
            const elevationMetric = document.querySelector('input[name="elevation-metric"]:checked').value;
            const metricLabels = {
                '_mean': 'Mean',
                '_median': 'Median',
                '_max': 'Max',
                '_min': 'Min',
                '_stdev': 'Std Dev'
            };
            const label = metricLabels[elevationMetric];
            const value = props[elevationMetric];
            return `<strong>${props.NAME} County</strong><br>${label}: ${value ? value.toFixed(1) : 0}`;
        },
        'noaa-inundation-layer': (e) => {
            return `<strong>NOAA Active Inundation</strong><br>Overlapping Flood Polygon`;
        },
        'noaa-at-risk-reaches-layer': (e) => {
            const props = e.features[0].properties;
            const flow = props.discharge_cfs ? `${props.discharge_cfs.toLocaleString()} cfs` : 'N/A';
            return `<strong>${props.name}</strong><br>Status: ${props.viz_status}<br>Current Flow: ${flow}`;
        },
        'bfe-layer': (e) => {
            const props = e.features[0].properties;
            const depth = props.FLOOD_DEPTH != null ? `${props.FLOOD_DEPTH} ft` : 'N/A';
            const bfe = props.WSEL_REG != null ? `${props.WSEL_REG} ft` : 'N/A';
            const bed = props.STRMBED_EL != null ? `${props.STRMBED_EL} ft` : 'N/A';
            return `<strong>${props.WTR_NM}</strong><br>BFE: ${bfe} | Streambed: ${bed}<br>Flood Depth: ${depth}`;
        },
        'floodplain-layer': (e) => {
            const props = e.features[0].properties;
            const isFloodway = props.ZONE_SUBTY === 'FLOODWAY';
            return `<strong>Zone ${props.FLD_ZONE}${isFloodway ? ' — Floodway' : ''}</strong><br>FEMA 100-Year Floodplain<br>Panel: ${props.DFIRM_ID}`;
        }
    };

    Object.keys(hoverLayers).forEach(layerId => {
        map.off('mousemove', layerId);
        map.off('mouseleave', layerId);
        if (!map.getLayer(layerId)) return;
        map.on('mousemove', layerId, (e) => {
            if (e.features.length > 0) {
                map.getCanvas().style.cursor = 'pointer';
                const popupHTML = hoverLayers[layerId](e);
                popup.setLngLat(e.lngLat).setHTML(popupHTML).addTo(map);
            }
        });
        map.on('mouseleave', layerId, () => {
            map.getCanvas().style.cursor = '';
            popup.remove();
        });
    });

    ['river-flood-layer', 'flash-flood-layer'].forEach(layerId => {
        map.off('mouseenter', layerId);
        map.off('mouseleave', layerId);
        if (!map.getLayer(layerId)) return;
        map.on('mouseenter', layerId, () => { map.getCanvas().style.cursor = 'pointer'; });
        map.on('mouseleave', layerId, () => { map.getCanvas().style.cursor = ''; });
    });

    map.off('click');
    map.on('click', (e) => {
        console.log('Map clicked at', e.lngLat);
        // Use a bounding box for click tolerance (helps with thin line layers like BFE)
        const bbox = [[e.point.x - 5, e.point.y - 5], [e.point.x + 5, e.point.y + 5]];
        const existingLayers = clickableLayers.filter(id => map.getLayer(id));
        const features = map.queryRenderedFeatures(bbox, { layers: existingLayers });

        if (!features.length) {
            closeModal(); // Close modal if user clicks empty space
            return;
        }

        console.log('Clicked on feature(s) from layers:', features.map(f => f.layer.id));
        popup.remove();
        const feature = features[0];
        let content = '';


        // Handle Infrastructure Clicks
        if (feature.layer.id.startsWith('infra-')) {
            const props = feature.properties;
            const type = INFRA_LAYERS[feature.layer.id.replace('-layer', '')].label;
            const name = props.NAME || props.FACNAME || props.COLLEGE || props.SHELTER_NAME || "Unknown Facility";
            const address = props.ADDRESS || props.E_ADDRESS || props.PHYSICAL_ADDRESS || props.address_1 || "No address listed";
            const city = props.CITY || props.E_CITY || props.city || "";

            content = `
                <h3>${name}</h3>
                <p class="location">${type}</p>
                <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                <p><strong>Address</strong></p>
                <p style="font-size: 1.1em; margin: 5px 0;">${address}</p>
                <p style="color: #666;">${city}</p>
            `;

            if (props.TELEPHONE && props.TELEPHONE !== 'NOT AVAILABLE') {
                content += `
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <p><strong>Contact</strong></p>
                    <p>${props.TELEPHONE}</p>
                `;
            }

            if (props.WEBSITE && props.WEBSITE !== 'NOT AVAILABLE') {
                content += `
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <p><a href="${props.WEBSITE}" target="_blank" style="color: var(--accent-color); text-decoration: none; font-weight: 600;">Visit Website &rarr;</a></p>
                `;
            }

            openModal(content);
            return;
        }

        switch (feature.layer.id) {
            case 'highlight-county-layer-fill':
                console.log("CLICKED ON 'highlight-county-layer-fill'");
                if (lastHighlightedData) {
                    console.log('Data found, building popup HTML...');
                    content = buildPopupHtmlFromData(lastHighlightedData);
                } else {
                    console.log('Data is NULL, showing generic popup.');
                    content = "<h3>Highlighted County</h3><p>No detailed data available for this query.</p>";
                }
                openModal(content); // Use your existing modal
                break;
            case 'forecast-layer':
                const forecastValue = feature.properties.predicted_precipitation_inches;
                content = `<h3>${feature.properties.COUNTY || feature.properties.name || 'Unknown'}</h3><p>Forecast Value: <strong>${forecastValue.toFixed(2)} in</strong></p>${createVisualizerHTML(forecastValue, "forecast")}`;
                openModal(content);
                break;
            case 'precipitation-layer':
                const precipValue = feature.properties.total_precipitation_inches;
                const currentYear = document.getElementById('precipitation-year-label').textContent;
                const currentMonth = document.getElementById('month-label').textContent;
                content = `<h3>${feature.properties.COUNTY || feature.properties.name || 'Unknown'}</h3>
                           <p><strong>Period:</strong> ${currentMonth} ${currentYear}</p>
                           <p>Total Precipitation: <strong>${precipValue.toFixed(2)} in</strong></p>
                           ${createVisualizerHTML(precipValue, "precipitation")}`;
                openModal(content);
                break;
            case 'landcover-layer':
                const lcProps = feature.properties;
                const lcType = document.querySelector('input[name="landcover-type"]:checked').value;
                const lcPerc = lcProps[`perc_${lcType}`];
                content = `<h3>Land Cover Data</h3>
                           <p><strong>County:</strong> ${lcProps.NAME}</p>
                           <p><strong>Category:</strong> ${lcType.charAt(0).toUpperCase() + lcType.slice(1)}</p>
                           <p><strong>Coverage:</strong> ${lcPerc ? lcPerc.toFixed(2) : 0}%</p>
                           <hr style="margin: 10px 0;">
                           <small>Forest: ${lcProps.perc_forest ? lcProps.perc_forest.toFixed(1) : 0}%</small><br>
                           <small>Urban: ${lcProps.perc_urban ? lcProps.perc_urban.toFixed(1) : 0}%</small><br>
                           <small>Agriculture: ${lcProps.perc_agriculture ? lcProps.perc_agriculture.toFixed(1) : 0}%</small><br>
                           <small>Water: ${lcProps.perc_water ? lcProps.perc_water.toFixed(1) : 0}%</small><br>
                           <small>Barren: ${lcProps.perc_barren ? lcProps.perc_barren.toFixed(1) : 0}%</small>
                           `;
                openModal(content);
                break;
            case 'elevation-layer':
                const elProps = feature.properties;
                content = `<h3>Elevation Data</h3>
                           <p><strong>County:</strong> ${elProps.NAME}</p>
                           <hr style="margin: 10px 0;">
                           <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
                               <div>
                                   <p style="margin: 0; font-size: 0.8em; color: #666;">Mean</p>
                                   <p style="margin: 0; font-weight: bold;">${elProps._mean ? elProps._mean.toFixed(1) : 0}</p>
                               </div>
                               <div>
                                   <p style="margin: 0; font-size: 0.8em; color: #666;">Median</p>
                                   <p style="margin: 0; font-weight: bold;">${elProps._median ? elProps._median.toFixed(1) : 0}</p>
                               </div>
                               <div>
                                   <p style="margin: 0; font-size: 0.8em; color: #666;">Max</p>
                                   <p style="margin: 0; font-weight: bold;">${elProps._max ? elProps._max.toFixed(1) : 0}</p>
                               </div>
                               <div>
                                   <p style="margin: 0; font-size: 0.8em; color: #666;">Min</p>
                                   <p style="margin: 0; font-weight: bold;">${elProps._min ? elProps._min.toFixed(1) : 0}</p>
                               </div>
                               <div style="grid-column: span 2;">
                                   <p style="margin: 0; font-size: 0.8em; color: #666;">Standard Deviation (Variability)</p>
                                   <p style="margin: 0; font-weight: bold;">${elProps._stdev ? elProps._stdev.toFixed(1) : 0}</p>
                               </div>
                           </div>
                           `;
                openModal(content);
                break;
            case 'river-flood-layer':
            case 'flash-flood-layer':
                const date = new Date(feature.properties.BEGIN_DATE).toLocaleDateString();
                const floodTitle = feature.layer.id === 'river-flood-layer' ? 'River Flood' : 'Flash Flood';
                content = `<h3>${floodTitle} Event</h3><p>County: <strong>${feature.properties.CZ_NAME_STR}</strong></p><p>Date: <strong>${date}</strong></p>`;
                openModal(content);
                break;
            case 'noaa-inundation-layer':
            case 'noaa-at-risk-reaches-layer':
                const noaaProps = feature.properties;
                const isReach = feature.layer.id === 'noaa-at-risk-reaches-layer';
                content = `
                    <h3>NOAA Flood Inundation Data</h3>
                    ${isReach ? `<p class="location">${noaaProps.name}</p>` : `<p class="location">Active Inundation Area</p>`}
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    ${isReach ? `
                    <p><strong>Status:</strong> <span style="color:${noaaProps.color}; font-weight:bold;">${noaaProps.viz_status}</span></p>
                    <p><strong>River Discharge:</strong> ${noaaProps.discharge_cfs ? noaaProps.discharge_cfs.toLocaleString() + ' cfs' : 'Unknown'}</p>
                    <p><strong>Time of Max:</strong> ${noaaProps.time_of_max || 'N/A'}</p>
                    ` : `
                    <p><strong>Feature ID:</strong> ${noaaProps.feature_id || 'N/A'}</p>
                    <p><strong>Current Streamflow:</strong> ${noaaProps.streamflow_cfs ? noaaProps.streamflow_cfs.toLocaleString() + ' cfs' : 'N/A'}</p>
                    <p><strong>Last Updated:</strong> ${noaaProps.update_time || 'N/A'}</p>
                    `}
                `;
                openModal(content);
                break;

            case 'bfe-layer':
                const bfeProps = feature.properties;
                const bfeDepth = bfeProps.FLOOD_DEPTH != null ? `${bfeProps.FLOOD_DEPTH} ft` : 'N/A';
                const bfeElev = bfeProps.WSEL_REG != null ? `${bfeProps.WSEL_REG} ft` : 'N/A';
                const bfeBed = bfeProps.STRMBED_EL != null ? `${bfeProps.STRMBED_EL} ft` : 'N/A';
                content = `
                    <h3>${bfeProps.WTR_NM}</h3>
                    <p class="location">FEMA Flood Cross-Section ${bfeProps.XS_LTR || ''}</p>
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
                        <div>
                            <p style="margin: 0; font-size: 0.8em; color: #666;">Base Flood Elevation</p>
                            <p style="margin: 0; font-weight: bold; font-size: 1.3em;">${bfeElev}</p>
                        </div>
                        <div>
                            <p style="margin: 0; font-size: 0.8em; color: #666;">Flood Depth</p>
                            <p style="margin: 0; font-weight: bold; font-size: 1.3em;">${bfeDepth}</p>
                        </div>
                        <div>
                            <p style="margin: 0; font-size: 0.8em; color: #666;">Streambed Elevation</p>
                            <p style="margin: 0; font-weight: bold;">${bfeBed}</p>
                        </div>
                        <div>
                            <p style="margin: 0; font-size: 0.8em; color: #666;">Datum</p>
                            <p style="margin: 0; font-weight: bold;">${bfeProps.V_DATUM || 'NAVD88'}</p>
                        </div>
                    </div>
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <p style="font-size: 0.8em; color: #888;">DFIRM Panel: ${bfeProps.DFIRM_ID || 'N/A'} | Type: Lettered, Mapped</p>
                `;
                openModal(content);
                break;
            case 'floodplain-layer': {
                const fpProps = feature.properties;
                const zoneLabels = {
                    'AE': 'Zone AE — High Risk (with BFE)',
                    'A':  'Zone A — High Risk (no BFE)',
                    'VE': 'Zone VE — Coastal High Hazard',
                    'AH': 'Zone AH — Shallow Ponding',
                    'AO': 'Zone AO — Sheet Flow'
                };
                const zoneLabel = zoneLabels[fpProps.FLD_ZONE] || `Zone ${fpProps.FLD_ZONE}`;
                const isFloodway = fpProps.ZONE_SUBTY === 'FLOODWAY';
                const bfeVal = fpProps.STATIC_BFE != null ? `${fpProps.STATIC_BFE} ft (NAVD88)` : 'Not established';
                const depthVal = fpProps.DEPTH != null ? `${fpProps.DEPTH} ft` : 'N/A';
                content = `
                    <h3>FEMA 100-Year Floodplain</h3>
                    <p class="location">${zoneLabel}${isFloodway ? ' · <strong style="color:#7f0000;">Floodway</strong>' : ''}</p>
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 10px;">
                        <div>
                            <p style="margin: 0; font-size: 0.8em; color: #666;">Base Flood Elevation</p>
                            <p style="margin: 0; font-weight: bold; font-size: 1.1em;">${bfeVal}</p>
                        </div>
                        <div>
                            <p style="margin: 0; font-size: 0.8em; color: #666;">Flood Depth</p>
                            <p style="margin: 0; font-weight: bold; font-size: 1.1em;">${depthVal}</p>
                        </div>
                        <div>
                            <p style="margin: 0; font-size: 0.8em; color: #666;">Study Type</p>
                            <p style="margin: 0; font-weight: bold;">${fpProps.STUDY_TYP || 'N/A'}</p>
                        </div>
                        <div>
                            <p style="margin: 0; font-size: 0.8em; color: #666;">SFHA</p>
                            <p style="margin: 0; font-weight: bold;">${fpProps.SFHA_TF === 'T' ? 'Yes' : 'No'}</p>
                        </div>
                    </div>
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <p style="font-size: 0.8em; color: #888;">DFIRM Panel: ${fpProps.DFIRM_ID || 'N/A'} | Source: FEMA NFHL</p>
                `;
                openModal(content);
                break;
            }
            case 'river-gauge-history-layer':
                const histProps = feature.properties;
                const histGageHeight = histProps.gageHeight !== null ? `${histProps.gageHeight.toFixed(2)} ${histProps.gageHeightUnit}` : 'N/A';
                const histDischarge = histProps.discharge !== null ? `${histProps.discharge.toLocaleString()} ${histProps.dischargeUnit}` : 'N/A';
                const histMaxHeight = histProps.gageHeightMax !== null ? `${histProps.gageHeightMax.toFixed(2)} ${histProps.gageHeightUnit}` : 'N/A';
                const histMaxDischarge = histProps.dischargeMax !== null ? `${histProps.dischargeMax.toLocaleString()} ${histProps.dischargeUnit}` : 'N/A';
                content = `
                    <h3>${histProps.siteName}</h3>
                    <p class="location">Year: ${histProps.year}</p>
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <p><strong>Annual Avg. Water Level</strong></p>
                    <p style="font-size: 1.5em; margin: 5px 0;">${histGageHeight}</p>
                    <p style="font-size: 0.8em; color: #666;">Max: ${histMaxHeight} | ${histProps.gageHeightReadings || 0} readings</p>
                    ${createVisualizerHTML(histProps.gageHeight || 0, "gauge-height")}
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <p><strong>Annual Avg. Flow Rate</strong></p>
                    <p style="font-size: 1.5em; margin: 5px 0;">${histDischarge}</p>
                    <p style="font-size: 0.8em; color: #666;">Max: ${histMaxDischarge} | ${histProps.dischargeReadings || 0} readings</p>
                `;
                openModal(content);
                break;
            case 'river-gauge-forecast-layer':
                const fcstProps = feature.properties;
                const fcstStage = fcstProps.primaryValue !== null ? `${fcstProps.primaryValue.toFixed(2)} ${fcstProps.primaryUnit}` : 'N/A';
                const fcstFlow = fcstProps.secondaryValue !== null ? `${fcstProps.secondaryValue.toLocaleString()} ${fcstProps.secondaryUnit}` : 'N/A';
                const fcstFlood = fcstProps.floodStage !== null ? `${fcstProps.floodStage} ${fcstProps.primaryUnit}` : 'N/A';
                const fcstAction = fcstProps.actionStage !== null ? `${fcstProps.actionStage} ${fcstProps.primaryUnit}` : 'N/A';
                const fcstTime = fcstProps.validTime ? new Date(fcstProps.validTime).toLocaleString() : 'N/A';
                const dataType = fcstProps.dataSource === 'forecast' ? 'Forecast' : 'Observed';
                const statusLabels = { 'major-flood': 'MAJOR FLOOD', 'moderate-flood': 'MODERATE FLOOD', 'minor-flood': 'MINOR FLOOD', 'near-flood': 'Near Flood Stage', 'action': 'Action Stage', 'normal': 'Normal' };
                const statusColors = { 'major-flood': '#7b2cbf', 'moderate-flood': '#8e44ad', 'minor-flood': '#c0392b', 'near-flood': '#e74c3c', 'action': '#f1c40f', 'normal': '#2ecc71' };
                content = `
                    <h3>${fcstProps.siteName}</h3>
                    <p class="location">${fcstProps.dayLabel} - ${dataType} as of: ${fcstTime}</p>
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <p><strong>Water Level (Stage)</strong></p>
                    <p style="font-size: 1.5em; margin: 5px 0;">${fcstStage}</p>
                    <p style="font-size: 0.85em; color: #666;">Flood Stage: ${fcstFlood} | Action Stage: ${fcstAction}</p>
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <p><strong>Flow Rate (Discharge)</strong></p>
                    <p style="font-size: 1.5em; margin: 5px 0;">${fcstFlow}</p>
                    <hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">
                    <p><strong>Status</strong></p>
                    <p style="font-size: 1.2em; margin: 5px 0; color: ${statusColors[fcstProps.status] || '#666'};">${statusLabels[fcstProps.status] || 'Unknown'}</p>
                `;
                openModal(content);
                break;
            case 'svi-layer':
                const props = feature.properties;
                const selectedThemeKey = document.getElementById('svi-theme-select').value;
                const selectedFactorKey = document.getElementById('svi-factor-select').value;
                content = `<h3>${props.COUNTY}</h3><p class="location">${props.LOCATION}</p>`;
                if (selectedThemeKey === 'RPL_THEMES_state') {
                    content += `<p>Overall Vulnerability Index: <strong>${props.RPL_THEMES_state.toFixed(3)}</strong></p>${createVisualizerHTML(props.RPL_THEMES_state, "svi")}<hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">`;
                    Object.keys(SVI_DATA).forEach(themeKey => {
                        if (themeKey !== 'RPL_THEMES_state') {
                            content += `<p>${SVI_DATA[themeKey].title} Index: <strong>${props[themeKey].toFixed(3)}</strong></p>`;
                        }
                    });
                } else {
                    const currentFactorIsTheme = selectedFactorKey === selectedThemeKey;
                    const factorToVisualize = currentFactorIsTheme ? selectedThemeKey : selectedFactorKey;
                    const factorTitle = currentFactorIsTheme ? `Theme: ${SVI_DATA[selectedThemeKey].title}` : SVI_DATA[selectedThemeKey].factors[selectedFactorKey];
                    content += `<p>${factorTitle} Index: <strong>${props[factorToVisualize].toFixed(3)}</strong></p>${createVisualizerHTML(props[factorToVisualize], "svi")}<hr style="border: none; height: 1px; background-color: var(--border-color); margin: 15px 0;">`;
                    for (const factorKey in SVI_DATA[selectedThemeKey].factors) {
                        content += `<p>${SVI_DATA[selectedThemeKey].factors[factorKey]} Index: <strong>${props[factorKey].toFixed(3)}</strong></p>`;
                    }
                }
                openModal(content);
                break;
        }
    });
}

/**
 * Clears the county highlight line, blur mask, and restores default borders.
 */
function clearCountyHighlight() {
    if (map.getSource('highlight-county-source')) {
        map.getSource('highlight-county-source').setData({ type: 'FeatureCollection', features: [] });
    }
    if (map.getLayer('county-mask-layer')) {
        map.setFilter('county-mask-layer', ["==", ["get", "COUNTY"], ""]);
    }
    // Show the default gray borders
    if (map.getLayer('all-counties-borders-layer')) {
        map.setLayoutProperty('all-counties-borders-layer', 'visibility', 'visible');
    }
}

function createVisualizerHTML(value, type) {
    let percentage = 0;
    let gradientClass = '';
    let labels = ['', ''];
    value = value || 0;
    if (type === 'svi') {
        percentage = value * 100;
        gradientClass = 'svi-gradient';
        labels = ['Least Vuln.', 'Most Vuln.'];
    } else if (type === 'precipitation') {
        percentage = Math.min(value / 100, 1) * 100;
        gradientClass = 'precip-gradient';
        labels = ['0 in', '100+ in'];
    } else if (type === 'forecast') {
        percentage = Math.min(value / 4, 1) * 100;
        gradientClass = 'forecast-gradient';
        labels = ['0 in', '4+ in'];
    } else if (type === 'gauge-height') {
        percentage = Math.min(value / 30, 1) * 100;
        gradientClass = 'gauge-height-gradient';
        labels = ['0 ft', '30+ ft'];
    }
    return `<div class="modal-visualizer"><div class="modal-gradient-bar"><div class="gradient-marker" style="left: ${percentage}%;"></div><div class="${gradientClass}"></div></div><div class="modal-labels"><span>${labels[0]}</span><span>${labels[1]}</span></div></div>`;
}

const modal = document.getElementById('modal');
const modalContent = document.getElementById('modal-content');
const modalCloseBtn = document.getElementById('modal-close-btn');

// Hover readout for the precipitation chart: nearest month to the pointer, exact inches.
function wirePrecipHover(root) {
    const svg = root.querySelector('svg.precip-svg');
    if (!svg) return;
    const pts = JSON.parse(svg.dataset.points || '[]');
    if (pts.length === 0) return;
    const L = +svg.dataset.l, iw = +svg.dataset.iw, T = +svg.dataset.t, ih = +svg.dataset.ih, yMax = +svg.dataset.ymax;
    const W = svg.viewBox.baseVal.width;
    const g = svg.querySelector('.precip-hover');
    const guide = g.querySelector('.ph-guide'), dot = g.querySelector('.ph-dot'), box = g.querySelector('.ph-box');
    const tMonth = g.querySelector('.ph-month'), tValue = g.querySelector('.ph-value');
    const xOf = i => L + (pts.length === 1 ? iw / 2 : i * iw / (pts.length - 1));
    const yOf = v => T + ih - (v / yMax) * ih;
    const show = (clientX) => {
        const pt = svg.createSVGPoint(); pt.x = clientX; pt.y = 0;
        const sx = pt.matrixTransform(svg.getScreenCTM().inverse()).x;
        const step = pts.length === 1 ? iw : iw / (pts.length - 1);
        const i = Math.max(0, Math.min(pts.length - 1, Math.round((sx - L) / step)));
        const [year, month, v] = pts[i]; const x = xOf(i), y = yOf(v);
        guide.setAttribute('x1', x); guide.setAttribute('x2', x);
        dot.setAttribute('cx', x); dot.setAttribute('cy', y);
        const bw = 112, bh = 34; let bx = x + 10, by = y - bh - 8;
        if (bx + bw > W - 4) bx = x - bw - 10;           // flip left near the right edge
        if (by < 2) by = y + 10;                         // drop below near the top
        box.setAttribute('x', bx); box.setAttribute('y', by);
        tMonth.setAttribute('x', bx + 8); tMonth.setAttribute('y', by + 13); tMonth.textContent = `${MONTHS_SHORT[month - 1]} ${year}`;
        tValue.setAttribute('x', bx + 8); tValue.setAttribute('y', by + 28); tValue.textContent = `${v.toFixed(2)} in`;
        g.style.display = '';
    };
    svg.addEventListener('mousemove', e => show(e.clientX));
    svg.addEventListener('touchstart', e => { show(e.touches[0].clientX); }, { passive: true });
    svg.addEventListener('touchmove', e => { show(e.touches[0].clientX); }, { passive: true });
    svg.addEventListener('mouseleave', () => { g.style.display = 'none'; });
}
function openModal(content) { modalContent.innerHTML = content; modal.classList.toggle('wide', content.includes('precip-section')); modal.classList.remove('hidden'); wirePrecipHover(modalContent); }
function closeModal() { modal.classList.add('hidden'); modal.classList.remove('wide'); modalContent.innerHTML = ''; }

document.addEventListener('DOMContentLoaded', () => {
    document.body.classList.add('sidebar-active');

    const sidebar = document.getElementById('sidebar');
    const sidebarToggle = document.getElementById('sidebar-toggle');
    const recenterButton = document.getElementById('recenter-button');
    const daySlider = document.getElementById('day-slider');
    const dayLabel = document.getElementById('day-label');
    const monthSlider = document.getElementById('month-slider');
    const monthLabel = document.getElementById('month-label');
    const yearSlider = document.getElementById('year-slider');
    const yearLabel = document.getElementById('year-label');
    const sviThemeSelect = document.getElementById('svi-theme-select');
    const sviFactorGroup = document.getElementById('svi-factor-group');
    const sviFactorSelect = document.getElementById('svi-factor-select');
    const accordionHeaders = document.querySelectorAll('.accordion-header');
    const riverFloodCheckbox = document.getElementById('river-flood-checkbox');
    const flashFloodCheckbox = document.getElementById('flash-flood-checkbox');
    const noaaFloodCheckbox = document.getElementById('noaa-flood-checkbox');

    // Wire up Infrastructure Checkboxes
    Object.keys(INFRA_LAYERS).forEach(key => {
        const cb = document.getElementById(key + '-checkbox');
        if (cb) cb.addEventListener('change', updateMapState);
    });

    accordionHeaders.forEach(header => {
        header.addEventListener('click', () => {
            const currentlyActive = document.querySelector('.accordion-header.active');
            if (currentlyActive && currentlyActive !== header) {
                currentlyActive.classList.remove('active');
                currentlyActive.nextElementSibling.classList.remove('active');
            }
            header.classList.toggle('active');
            header.nextElementSibling.classList.toggle('active');
            // Load precipitation data on first accordion open
            if (header.dataset.category === 'precipitation' && header.classList.contains('active')) {
                const m = months[parseInt(document.getElementById('month-slider').value)];
                const y = parseInt(document.getElementById('precipitation-year-slider').value);
                loadPrecipitationData(y, m);
            }
            updateMapState();
            closeModal(); // Close any open modal/popup when changing categories
        });
    });

    for (const key in SVI_DATA) { sviThemeSelect.add(new Option(SVI_DATA[key].title, key)); }
    sviThemeSelect.dispatchEvent(new Event('change'));

    sidebarToggle.addEventListener('click', () => {
        document.body.classList.toggle('sidebar-active');
    });

    sidebar.addEventListener('transitionend', () => {
        map.resize();
        map.flyTo(INITIAL_VIEW_STATE);
    });

    recenterButton.addEventListener('click', () => map.flyTo(INITIAL_VIEW_STATE));
    modalCloseBtn.addEventListener('click', closeModal);

    daySlider.addEventListener('input', (e) => {
        const dayIndex = parseInt(e.target.value, 10);
        dayLabel.textContent = dayLabels[dayIndex];
        if (map.getSource('forecast-data') && forecastData.length > 0) {
            map.getSource('forecast-data').setData(forecastData[dayIndex]);
        }
    });

    sviThemeSelect.addEventListener('change', (e) => {
        const selectedThemeKey = e.target.value; const themeData = SVI_DATA[selectedThemeKey]; sviFactorSelect.innerHTML = ''; if (themeData.factors) { sviFactorGroup.style.display = 'block'; sviFactorSelect.add(new Option(`Theme: ${themeData.title}`, selectedThemeKey)); for (const factorKey in themeData.factors) { sviFactorSelect.add(new Option(themeData.factors[factorKey], factorKey)); } } else { sviFactorGroup.style.display = 'none'; } updateSviLayer();
    });
    sviFactorSelect.addEventListener('change', updateSviLayer);

    // Land Cover Controls
    const landcoverRadios = document.querySelectorAll('input[name="landcover-type"]');
    const updateLandcoverLayer = () => {
        const type = document.querySelector('input[name="landcover-type"]:checked').value;
        const legend = document.getElementById('landcover-legend');

        let propertyName = 'perc_forest';
        let colorScale = ['interpolate', ['linear'], ['get', 'perc_forest'], 0, '#f7fcb9', 40, '#addd8e', 80, '#31a354'];

        let labelLeft = 'Low';
        let labelRight = 'High';
        let gradientStyle = 'linear-gradient(to right, #f7fcb9, #31a354)'; // Default Forest

        if (type === 'urban') {
            propertyName = 'perc_urban';
            colorScale = ['interpolate', ['linear'], ['get', 'perc_urban'], 0, '#fee5d9', 5, '#fcae91', 20, '#cb181d'];
            gradientStyle = 'linear-gradient(to right, #fee5d9, #cb181d)';
        } else if (type === 'agriculture') {
            propertyName = 'perc_agriculture';
            colorScale = ['interpolate', ['linear'], ['get', 'perc_agriculture'], 0, '#ffffe5', 40, '#fe9929', 80, '#cc4c02'];
            gradientStyle = 'linear-gradient(to right, #ffffe5, #cc4c02)';
        } else if (type === 'water') {
            propertyName = 'perc_water';
            colorScale = ['interpolate', ['linear'], ['get', 'perc_water'], 0, '#deebf7', 2, '#9ecae1', 10, '#3182bd'];
            gradientStyle = 'linear-gradient(to right, #deebf7, #3182bd)';
        } else if (type === 'barren') {
            propertyName = 'perc_barren';
            colorScale = ['interpolate', ['linear'], ['get', 'perc_barren'], 0, '#f0f0f0', 1, '#bdbdbd', 5, '#636363'];
            gradientStyle = 'linear-gradient(to right, #f0f0f0, #636363)';
        }

        if (map.getLayer('landcover-layer')) {
            map.setPaintProperty('landcover-layer', 'fill-color', colorScale);
            // Ignore error about ensureLandcoverProcessed if it wasn't defined. The original code seemed to have it or I added it by mistake? 
            if (typeof ensureLandcoverProcessed === "function") ensureLandcoverProcessed();
        }
        if (legend) {
            const isLandcoverActive = document.querySelector('.accordion-header[data-category="landcover"]').classList.contains('active');
            legend.style.display = isLandcoverActive ? 'block' : 'none';
            // Update Legend UI
            const gradientBar = legend.querySelector('.precip-gradient');
            if (gradientBar) gradientBar.style.background = gradientStyle;
        }
    };
    landcoverRadios.forEach(radio => radio.addEventListener('change', updateLandcoverLayer));

    // Elevation Controls
    const elevationRadios = document.querySelectorAll('input[name="elevation-metric"]');
    const updateElevationLayer = () => {
        const metric = document.querySelector('input[name="elevation-metric"]:checked').value;
        const legend = document.getElementById('elevation-legend');

        let colorScale;
        let legendLabels = ['0', '750+'];

        if (metric === '_stdev') {
            // Standard deviation is much smaller, use a different scale (e.g. 0 to 100)
            colorScale = [
                'interpolate', ['linear'], ['coalesce', ['get', metric], 0],
                0, '#f2ebd9',
                15, '#e8d6b3',
                30, '#dcb98a',
                45, '#ce9c62',
                60, '#bc7e3d',
                75, '#a6611a',
                90, '#814404',
                100, '#542800'
            ];
            legendLabels = ['0', '100+'];
        } else {
            colorScale = [
                'interpolate', ['linear'], ['coalesce', ['get', metric], 0],
                0, '#f2ebd9',
                100, '#e8d6b3',
                200, '#dcb98a',
                300, '#ce9c62',
                400, '#bc7e3d',
                500, '#a6611a',
                600, '#814404',
                750, '#542800'
            ];
        }

        if (map.isStyleLoaded() && map.getLayer('elevation-layer')) {
            map.setPaintProperty('elevation-layer', 'fill-color', colorScale);
        }

        // Update Legend values if it's visible based on the scale
        if (legend) {
            const labelSpans = legend.querySelectorAll('.precip-labels span');
            if (labelSpans.length === 2) {
                labelSpans[0].textContent = legendLabels[0];
                labelSpans[1].textContent = legendLabels[1];
            }
        }
    };
    elevationRadios.forEach(r => r.addEventListener('change', updateElevationLayer));

    // BFE Color Mode Controls
    const bfeRadios = document.querySelectorAll('input[name="bfe-color-mode"]');
    const updateBfeLayer = () => {
        const mode = document.querySelector('input[name="bfe-color-mode"]:checked').value;
        const legend = document.getElementById('bfe-legend');
        const legendTitle = document.getElementById('bfe-legend-title');
        const gradient = document.getElementById('bfe-gradient');
        const labels = document.getElementById('bfe-labels');

        let colorScale;
        if (mode === 'depth') {
            colorScale = [
                'interpolate', ['linear'],
                ['coalesce', ['get', 'FLOOD_DEPTH'], 0],
                0, '#ffffb2',
                5, '#fecc5c',
                10, '#fd8d3c',
                20, '#f03b20',
                30, '#bd0026'
            ];
            if (legendTitle) legendTitle.textContent = 'Flood Depth (ft)';
            if (gradient) gradient.style.background = 'linear-gradient(to right, #ffffb2, #fecc5c, #fd8d3c, #f03b20, #bd0026)';
            if (labels) labels.innerHTML = '<span>0</span><span>5</span><span>10</span><span>20</span><span>30+</span>';
        } else {
            colorScale = [
                'interpolate', ['linear'],
                ['coalesce', ['get', 'WSEL_REG'], 0],
                0, '#edf8fb',
                100, '#b2e2e2',
                300, '#66c2a4',
                600, '#238b45',
                1000, '#005a32'
            ];
            if (legendTitle) legendTitle.textContent = 'BFE Elevation (ft NAVD88)';
            if (gradient) gradient.style.background = 'linear-gradient(to right, #edf8fb, #b2e2e2, #66c2a4, #238b45, #005a32)';
            if (labels) labels.innerHTML = '<span>0</span><span>100</span><span>300</span><span>600</span><span>1000+</span>';
        }

        if (map.getLayer('bfe-layer')) {
            map.setPaintProperty('bfe-layer', 'line-color', colorScale);
        }
    };
    bfeRadios.forEach(radio => radio.addEventListener('change', updateBfeLayer));

    // Precipitation Controls
    const precYearSlider = document.getElementById('precipitation-year-slider');
    const updatePrecipitation = () => {
        const m = months[parseInt(monthSlider.value)];
        const y = parseInt(precYearSlider.value);
        document.getElementById('month-label').textContent = m.charAt(0).toUpperCase() + m.slice(1);
        document.getElementById('precipitation-year-label').textContent = y;
        loadPrecipitationData(y, m);
    };
    monthSlider.addEventListener('input', updatePrecipitation);
    if (precYearSlider) precYearSlider.addEventListener('input', updatePrecipitation);
    yearSlider.addEventListener('input', (e) => {
        const year = years[parseInt(e.target.value, 10)];
        yearLabel.textContent = year;
        updateFloodDataSources();
    });

    // Gauge history year slider
    const gaugeYearSlider = document.getElementById('gauge-year-slider');
    const gaugeYearLabel = document.getElementById('gauge-year-label');
    gaugeYearSlider.addEventListener('input', (e) => {
        const year = years[parseInt(e.target.value, 10)];
        gaugeYearLabel.textContent = year;
        fetchRiverGaugeHistoryData(year);
    });

    // Gauge forecast day slider
    const gaugeForecastDaySlider = document.getElementById('gauge-forecast-day-slider');
    const gaugeForecastDayLabel = document.getElementById('gauge-forecast-day-label');
    gaugeForecastDaySlider.addEventListener('input', (e) => {
        const dayIndex = parseInt(e.target.value, 10);
        gaugeForecastDayLabel.textContent = gaugeForecastDayLabels[dayIndex];
        if (map.getSource('river-gauge-forecast-data') && riverGaugeForecastData.length > dayIndex) {
            map.getSource('river-gauge-forecast-data').setData(riverGaugeForecastData[dayIndex]);
        }
    });

    riverFloodCheckbox.addEventListener('change', updateFloodLayersVisibility);
    flashFloodCheckbox.addEventListener('change', updateFloodLayersVisibility);
    noaaFloodCheckbox.addEventListener('change', updateFloodLayersVisibility);

    console.log('Map script loaded. Attaching event listeners...');
    window.addEventListener('highlightCounty', (event) => {
        const countyName = event.detail.countyName;
        console.log('highlightCounty event HEARD! County:', countyName);
        if (countyName) {
            highlightCountyOnMap(countyName);
        }
    });
    window.addEventListener('setPopupData', (event) => {
        console.log('setPopupData event HEARD! Data:', event.detail.data);
        lastHighlightedData = event.detail.data;
    });

    // --- MAP LAYER CONTROL VIA CHAT ---
    window.addEventListener('setMapLayer', (event) => {
        const { layer, year, month } = event.detail;
        console.log('setMapLayer event HEARD!', { layer, year, month });
        if (layer === 'precipitation') {
            showPrecipitationLayer(year, month);
        }
    });

    function showPrecipitationLayer(year, month) {
        // 1. Open sidebar if closed
        if (!document.body.classList.contains('sidebar-active')) {
            document.body.classList.add('sidebar-active');
        }

        // 2. Deactivate current accordion, activate precipitation
        const currentlyActive = document.querySelector('.accordion-header.active');
        if (currentlyActive) {
            currentlyActive.classList.remove('active');
            currentlyActive.nextElementSibling.classList.remove('active');
        }
        const precHeader = document.querySelector('.accordion-header[data-category="precipitation"]');
        if (precHeader) {
            precHeader.classList.add('active');
            precHeader.nextElementSibling.classList.add('active');
        }

        // 3. Set year slider (value = year directly, e.g. 2020-2025)
        const precYearSlider = document.getElementById('precipitation-year-slider');
        if (precYearSlider) {
            precYearSlider.value = year;
            document.getElementById('precipitation-year-label').textContent = year;
        }

        // 4. Set month slider (0-indexed: 0=Jan, 11=Dec)
        const monthSlider = document.getElementById('month-slider');
        if (monthSlider) {
            const monthIndex = month - 1; // Convert 1-indexed to 0-indexed
            monthSlider.value = monthIndex;
            const monthName = months[monthIndex];
            document.getElementById('month-label').textContent = monthName.charAt(0).toUpperCase() + monthName.slice(1);
        }

        // 5. Update map data source
        const monthName = months[month - 1];
        loadPrecipitationData(year, monthName);

        // 6. Directly set precipitation layer visible (updateMapState may skip if style still loading)
        if (map.getLayer('precipitation-layer')) {
            map.setLayoutProperty('precipitation-layer', 'visibility', 'visible');
        }
        const precLegend = document.getElementById('precipitation-legend');
        if (precLegend) precLegend.style.display = 'block';

        // Also hide other layers/legends that might be active
        updateMapState();
    }
});

map.on('load', () => {
    addSourcesAndLayers();
    updateMapState();
    setupInteractionListeners();
    fetchForecastData();

    fetchRiverGaugeHistoryData(years[0]); // Fetch initial year (2020)
    fetchRiverGaugeForecastData(); // Fetch river gauge forecasts
    fetchNoaaFloodData(); // Fetch NOAA active flood polygons

    fetch('svi-data/alabama_svi_tracts_master.geojson')
        .then(res => res.json())
        .then(geojson => {
            allCountyGeometries = geojson.features;
            console.log(`Loaded ${allCountyGeometries.length} county geometries for highlighting.`);

            if (map.getSource('all-counties-source')) {
                map.getSource('all-counties-source').setData(geojson);
            }
        })
        .catch(err => console.error("Error loading county geometry file:", err));
});

function updateFloodDataSources() {
    if (!map.getSource('river-flood-data')) return;
    const year = years[parseInt(document.getElementById('year-slider').value, 10)];
    map.getSource('river-flood-data').setData(`flood-data/Flood_Events_${year}.geojson`);
    map.getSource('flash-flood-data').setData(`flood-data/flash-flood-events/AL_Flood_Events_${year}.geojson`);
}

function updateFloodLayersVisibility() {
    if (!map.getLayer('river-flood-layer')) return;
    const isFloodsActive = document.querySelector('.accordion-header[data-category="floods"]').classList.contains('active');
    const riverVisible = document.getElementById('river-flood-checkbox').checked && isFloodsActive;
    const flashVisible = document.getElementById('flash-flood-checkbox').checked && isFloodsActive;

    const activeFloodsHeader = document.querySelector('.accordion-header[data-category="active-floods"]');
    const isActiveFloodsActive = activeFloodsHeader ? activeFloodsHeader.classList.contains('active') : false;
    const noaaVisible = document.getElementById('noaa-flood-checkbox') && document.getElementById('noaa-flood-checkbox').checked && isActiveFloodsActive;

    map.setLayoutProperty('river-flood-layer', 'visibility', riverVisible ? 'visible' : 'none');
    map.setLayoutProperty('flash-flood-layer', 'visibility', flashVisible ? 'visible' : 'none');

    if (map.getLayer('noaa-inundation-layer')) {
        map.setLayoutProperty('noaa-inundation-layer', 'visibility', noaaVisible ? 'visible' : 'none');
    }
    if (map.getLayer('noaa-at-risk-reaches-layer')) {
        map.setLayoutProperty('noaa-at-risk-reaches-layer', 'visibility', noaaVisible ? 'visible' : 'none');
    }
}

function updateSviLayer() {
    const themeSelect = document.getElementById('svi-theme-select');
    const factorSelect = document.getElementById('svi-factor-select');
    const legendTitle = document.getElementById('svi-legend-title');
    let propertyToDisplay = themeSelect.value;
    let title = SVI_DATA[propertyToDisplay].title;
    if (SVI_DATA[propertyToDisplay].factors && factorSelect.value !== propertyToDisplay) {
        propertyToDisplay = factorSelect.value;
        title = SVI_DATA[themeSelect.value].factors[propertyToDisplay];
    }
    if (map.getLayer('svi-layer')) {
        map.setPaintProperty('svi-layer', 'fill-color', ['interpolate', ['linear'], ['coalesce', ['get', propertyToDisplay], 0], 0, '#4d9221', 0.5, '#f1b621', 1, '#c51b7d']);
    }
    legendTitle.textContent = title;
}

function updateMapState() {
    if (!map.isStyleLoaded()) return;

    clearCountyHighlight(); // Clear any existing highlight/mask

    const activeHeader = document.querySelector('.accordion-header.active');
    const selectedCategory = activeHeader ? activeHeader.dataset.category : null;

    const legends = {
        forecast: document.getElementById('forecast-legend'),
        precipitation: document.getElementById('precipitation-legend'),
        floods: document.getElementById('flood-legend'),
        svi: document.getElementById('svi-legend'),
        'gauge-history': document.getElementById('gauge-history-legend'),
        'gauge-forecast': document.getElementById('gauge-forecast-legend'),
        'gauge-forecast': document.getElementById('gauge-forecast-legend'),
        infrastructure: document.getElementById('infrastructure-legend'),
        landcover: document.getElementById('landcover-legend'),
        elevation: document.getElementById('elevation-legend'),
        bfe: document.getElementById('bfe-legend'),
        floodplain: document.getElementById('floodplain-legend')
    };
    const layers = {
        forecast: ['forecast-layer'],
        precipitation: ['precipitation-layer'],
        floods: ['river-flood-layer', 'flash-flood-layer'],
        'active-floods': ['noaa-inundation-layer', 'noaa-at-risk-reaches-layer'],
        svi: ['svi-layer'],
        'gauge-history': ['river-gauge-history-layer'],
        'gauge-forecast': ['river-gauge-forecast-layer'],
        infrastructure: Object.keys(INFRA_LAYERS).map(k => k + '-layer'),
        landcover: ['landcover-layer'],
        elevation: ['elevation-layer'],
        bfe: ['bfe-layer'],
        floodplain: ['floodplain-layer', 'floodplain-outline-layer']
    };

    for (const category in layers) {
        const isSelected = category === selectedCategory;
        if (legends[category]) legends[category].style.display = isSelected ? 'block' : 'none';

        layers[category].forEach(layerId => {
            if (map.getLayer(layerId)) {
                let visibility = 'none';
                if (isSelected) {
                    if (category === 'floods') {
                        const checkboxId = layerId.replace('-layer', '-checkbox');
                        visibility = document.getElementById(checkboxId)?.checked ? 'visible' : 'none';
                    } else if (category === 'active-floods') {
                        visibility = document.getElementById('noaa-flood-checkbox')?.checked ? 'visible' : 'none';
                    } else if (category === 'infrastructure') {
                        const key = layerId.replace('-layer', '');
                        const cb = document.getElementById(key + '-checkbox');
                        visibility = cb && cb.checked ? 'visible' : 'none';
                    } else {
                        visibility = 'visible';
                    }
                }
                map.setLayoutProperty(layerId, 'visibility', visibility);
            }
        });
    }
}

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

/**
 * Finds, highlights, and zooms to a county on the map.
 */
function highlightCountyOnMap(countyName) {
    if (!countyName || allCountyGeometries.length === 0) {
        console.warn('Cannot highlight county: No name provided or geometries not loaded.');
        return;
    }
    console.log(`Highlighting county: ${countyName}`);

    const countyFeatures = allCountyGeometries.filter(
        f => f.properties.COUNTY && f.properties.COUNTY.toLowerCase().includes(countyName.toLowerCase())
    );

    if (countyFeatures.length > 0) {
        const featureCollection = { type: 'FeatureCollection', features: countyFeatures };

        // 1. Update the highlight line
        map.getSource('highlight-county-source').setData(featureCollection);

        // 2. Calculate the center of all found tracts
        let lngSum = 0;
        let latSum = 0;
        countyFeatures.forEach(feature => {
            const center = getCountyCenter(feature);
            lngSum += center.lng;
            latSum += center.lat;
        });
        const countyCenter = {
            lng: lngSum / countyFeatures.length,
            lat: latSum / countyFeatures.length
        };

        // 3. Fly the map
        map.flyTo({
            center: [countyCenter.lng, countyCenter.lat],
            zoom: 9, // <-- Increased zoom level for a single county
            padding: 40
        });

        // 4. Update the mask filter
        const highlightedCountyName = countyFeatures[0].properties.COUNTY;
        map.setFilter('county-mask-layer', ["!=", ["get", "COUNTY"], highlightedCountyName]);

        // 5. Hide the default gray borders
        map.setLayoutProperty('all-counties-borders-layer', 'visibility', 'none');

    } else {
        console.warn(`County "${countyName}" not found in geometries.`);
        // Clear highlight line
        map.getSource('highlight-county-source').setData({ type: 'FeatureCollection', features: [] });

        // Reset the mask filter
        map.setFilter('county-mask-layer', ["==", ["get", "COUNTY"], ""]);

        // Show the default gray borders again
        map.setLayoutProperty('all-counties-borders-layer', 'visibility', 'visible');
    }
}
/**
 * Main function to build the modal's HTML from the cached data.
 * This mimics the structure of your Markdown/PDF reports.
 */
// ---- Precipitation history: compact chart for the county modal (no deps, inline SVG) ----
const MONTHS_SHORT = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];

function precipWindowFromQuery(query, rows) {
    const years = [...new Set((query || '').match(/\b(?:19|20)\d{2}\b/g) || [])].map(Number).sort();
    if (years.length >= 2) return rows.filter(r => r.year >= years[0] && r.year <= years[years.length - 1]);
    if (years.length === 1) return rows.filter(r => r.year === years[0]);
    return rows;
}

function buildPrecipHistorySection(rowsAll, query, locName) {
    const rows = precipWindowFromQuery(query, rowsAll)
        .filter(r => typeof r.precipitation_in === 'number')
        .sort((a, b) => a.year - b.year || a.month - b.month);
    if (rows.length === 0) return '';

    const W = 520, H = 210, L = 34, R = 12, T = 26, B = 30;
    const iw = W - L - R, ih = H - T - B;
    const maxV = Math.max(...rows.map(r => r.precipitation_in), 1);
    const yMax = Math.ceil(maxV / 2) * 2;                // round to 2-inch steps
    const x = i => L + (rows.length === 1 ? iw / 2 : i * iw / (rows.length - 1));
    const y = v => T + ih - (v / yMax) * ih;
    const mean = rows.reduce((s, r) => s + r.precipitation_in, 0) / rows.length;
    const iMax = rows.reduce((b, r, i) => r.precipitation_in > rows[b].precipitation_in ? i : b, 0);
    const iMin = rows.reduce((b, r, i) => r.precipitation_in < rows[b].precipitation_in ? i : b, 0);
    const label = r => `${MONTHS_SHORT[r.month - 1]} ${r.year}`;

    const line = rows.map((r, i) => `${i ? 'L' : 'M'}${x(i).toFixed(1)},${y(r.precipitation_in).toFixed(1)}`).join(' ');
    const area = `${line} L${x(rows.length - 1).toFixed(1)},${y(0)} L${x(0).toFixed(1)},${y(0)} Z`;

    // year bands + labels
    const years = [...new Set(rows.map(r => r.year))];
    const bands = years.map((yr, k) => {
        const first = rows.findIndex(r => r.year === yr);
        const last = rows.length - 1 - [...rows].reverse().findIndex(r => r.year === yr);
        const x0 = first === 0 ? L : (x(first - 1) + x(first)) / 2;
        const x1 = last === rows.length - 1 ? L + iw : (x(last) + x(last + 1)) / 2;
        return `<rect x="${x0.toFixed(1)}" y="${T}" width="${(x1 - x0).toFixed(1)}" height="${ih}" fill="${k % 2 ? '#eff6ff' : '#ffffff'}"/>` +
               `<text x="${((x0 + x1) / 2).toFixed(1)}" y="${T - 9}" text-anchor="middle" font-size="11" font-weight="600" fill="#334155">${yr}</text>`;
    }).join('');

    const ticks = [0, yMax / 2, yMax].map(v =>
        `<line x1="${L}" x2="${L + iw}" y1="${y(v)}" y2="${y(v)}" stroke="#e2e8f0" stroke-width="1"/>` +
        `<text x="${L - 6}" y="${y(v) + 4}" text-anchor="end" font-size="10" fill="#64748b">${v}</text>`).join('');

    const mark = (i, color, dy) => {
        const r = rows[i]; const px = x(i), py = y(r.precipitation_in);
        const tx = Math.min(Math.max(px, L + 40), L + iw - 40);
        // no room above a peak: put the label beside the point instead of over the spike
        const beside = dy < 0 && py < T + 16;
        const lx = beside ? (px > L + iw / 2 ? px - 8 : px + 8) : tx;
        const anchor = beside ? (px > L + iw / 2 ? 'end' : 'start') : 'middle';
        const ly = beside ? py + 4 : py + dy;
        return `<circle cx="${px.toFixed(1)}" cy="${py.toFixed(1)}" r="4" fill="${color}" stroke="#fff" stroke-width="1.5"/>` +
               `<text x="${lx.toFixed(1)}" y="${ly.toFixed(1)}" text-anchor="${anchor}" font-size="10.5" font-weight="600" fill="${color}">${label(r)} · ${r.precipitation_in.toFixed(1)} in</text>`;
    };

    const svg = `
<svg class="precip-svg" viewBox="0 0 ${W} ${H}" width="100%" style="display:block;font-family:Poppins,system-ui,sans-serif;touch-action:none" role="img" aria-label="Monthly precipitation, ${rows.length} months" data-l="${L}" data-iw="${iw}" data-t="${T}" data-ih="${ih}" data-ymax="${yMax}" data-points='${JSON.stringify(rows.map(r => [r.year, r.month, +r.precipitation_in.toFixed(2)]))}'>
  ${bands}
  ${ticks}
  <path d="${area}" fill="#3b82f6" fill-opacity="0.14"/>
  <path d="${line}" fill="none" stroke="#2563eb" stroke-width="1.8" stroke-linejoin="round"/>
  <line x1="${L}" x2="${L + iw}" y1="${y(mean)}" y2="${y(mean)}" stroke="#0f172a" stroke-dasharray="4 4" stroke-width="1" opacity=".55"/>
  <text x="${L + iw - 2}" y="${(y(mean) - 4).toFixed(1)}" text-anchor="end" font-size="10" fill="#0f172a" opacity=".7">avg ${mean.toFixed(1)} in</text>
  ${mark(iMax, '#1d4ed8', -9)}
  ${mark(iMin, '#d97706', 16)}
  <text x="${L - 6}" y="${T - 9}" text-anchor="end" font-size="10" fill="#64748b">in</text>
  <g class="precip-hover" style="display:none;pointer-events:none">
    <line class="ph-guide" x1="0" x2="0" y1="${T}" y2="${T + ih}" stroke="#0f172a" stroke-width="1" opacity=".35"/>
    <circle class="ph-dot" r="5" fill="#2563eb" stroke="#fff" stroke-width="2"/>
    <rect class="ph-box" rx="5" height="34" width="112" fill="#0f172a" opacity=".92"/>
    <text class="ph-month" font-size="10" fill="#cbd5e1"></text>
    <text class="ph-value" font-size="12.5" font-weight="700" fill="#fff"></text>
  </g>
  <rect x="${L}" y="${T}" width="${iw}" height="${ih}" fill="transparent" style="cursor:crosshair"/>
</svg>`;

    // yearly totals as chips with mini bars
    const totals = years.map(yr => ({ yr, total: rows.filter(r => r.year === yr).reduce((s, r) => s + r.precipitation_in, 0), n: rows.filter(r => r.year === yr).length }));
    const maxTotal = Math.max(...totals.map(t => t.total));
    const minTotal = Math.min(...totals.map(t => t.total));
    const chips = totals.map(t => {
        const tone = t.total === maxTotal ? '#1d4ed8' : t.total === minTotal ? '#d97706' : '#64748b';
        return `<div class="precip-chip"><div class="precip-chip-top"><span style="color:${tone};font-weight:700">${t.yr}</span><span>${t.total.toFixed(1)} in${t.n < 12 ? ` <small>(${t.n} mo)</small>` : ''}</span></div>` +
               `<div class="precip-bar"><div style="width:${(100 * t.total / maxTotal).toFixed(0)}%;background:${tone}"></div></div></div>`;
    }).join('');

    const first = rows[0], last = rows[rows.length - 1];
    return `
<div class="precip-section">
  <h4>Monthly precipitation</h4>
  <p class="precip-sub">${label(first)} – ${label(last)} · ${rows.length} months · monthly totals in inches</p>
  ${svg}
  <div class="precip-chips">${chips}</div>
  <p class="precip-note"><b style="color:#1d4ed8">●</b> wettest ${label(rows[iMax])} (${rows[iMax].precipitation_in.toFixed(1)} in) &nbsp; <b style="color:#d97706">●</b> driest ${label(rows[iMin])} (${rows[iMin].precipitation_in.toFixed(1)} in) &nbsp; dashed = average</p>
</div>`;
}

function buildPopupHtmlFromData(context) {
    const locationData = context.filtered_data?.[0];
    if (!locationData) {
        return "<h3>Error</h3><p>Could not find location data.</p>";
    }

    const locName = locationData.input_location?.name || "Selected Area";

    const sections = [
        {
            condition: locationData.county_data,
            builder: () => buildCountyTable(locationData.county_data)
        },
        {
            condition: locationData.precipitation_history?.length > 0,
            builder: () => buildPrecipHistorySection(locationData.precipitation_history, context.query, locName)
        },
        {
            condition: locationData.social_vulnerability_index,
            builder: () => buildSviTable(locationData.social_vulnerability_index)
        },
        {
            condition: locationData.precipitation_forecast?.length > 0,
            builder: () => buildForecastTable(locationData.precipitation_forecast)
        },
        {
            condition: locationData.flood_event_history?.length > 0,
            builder: () => buildFloodHistoryTable(locationData.flood_event_history)
        },
        {
            condition: locationData.river_gauges?.length > 0,
            builder: () => buildRiverGaugeTable(locationData.river_gauges)
        },
        {
            condition: locationData.critical_infrastructure?.length > 0,
            builder: () => buildInfrastructureTable(locationData.critical_infrastructure)
        },
        {
            condition: locationData.land_cover,
            builder: () => buildLandCoverTable(locationData.land_cover)
        },
        {
            condition: locationData.elevation_data,
            builder: () => buildElevationTable(locationData.elevation_data)
        }
    ];

    const sectionsHtml = sections
        .filter(s => s.condition)
        .map(s => s.builder())
        .join('');

    return `<h3>${locName}</h3>${sectionsHtml}`;
}

/** Helper function to build County Info table */
function buildCountyTable(data) {
    return `
        <h4>County Information</h4>
        <table class="modal-table">
            <tr><td>County</td><td>${data.county_name || 'N/A'}</td></tr>
            <tr><td>State</td><td>${data.state_name || 'N/A'}</td></tr>
            <tr><td>FIPS Code</td><td>${data.fips_code || 'N/A'}</td></tr>
            <tr><td>Area (sq mi)</td><td>${data.area_sqmi?.toFixed(2) || 'N/A'}</td></tr>
        </table>
    `;
}

/** Helper function to build Elevation table */
function buildElevationTable(data) {
    if (!data) return '';
    return `
        <h4>Elevation Data</h4>
        <table class="modal-table">
            <tr><td>Mean</td><td>${data.mean_elevation_ft !== null ? data.mean_elevation_ft + ' ft' : 'N/A'}</td></tr>
            <tr><td>Median</td><td>${data.median_elevation_ft !== null ? data.median_elevation_ft + ' ft' : 'N/A'}</td></tr>
            <tr><td>Min</td><td>${data.min_elevation_ft !== null ? data.min_elevation_ft + ' ft' : 'N/A'}</td></tr>
            <tr><td>Max</td><td>${data.max_elevation_ft !== null ? data.max_elevation_ft + ' ft' : 'N/A'}</td></tr>
            <tr><td>Std Dev</td><td>${data.stdev_elevation_ft !== null ? data.stdev_elevation_ft + ' ft' : 'N/A'}</td></tr>
        </table>
    `;
}

/** Helper function to build SVI table */
function buildSviTable(data) {
    let themesHtml = Object.entries(data.themes || {})
        .map(([key, value]) => `<tr><td>${key}</td><td>${value?.toFixed(2) || 'N/A'}</td></tr>`)
        .join('');

    return `
        <h4>Social Vulnerability Index (SVI)</h4>
        <table class="modal-table">
            <tr><td>Overall (National)</td><td><b>${data.overall_ranking?.national?.toFixed(2) || 'N/A'}</b></td></tr>
            <tr><td>Overall (State)</td><td><b>${data.overall_ranking?.state?.toFixed(2) || 'N/A'}</b></td></tr>
            ${themesHtml}
        </table>
    `;
}

/** Helper function to build Forecast table */
function buildForecastTable(data) {
    let forecastHtml = data.slice(0, 6) // Show first 6 hours
        .map(hour => `
            <tr>
                <td>${hour.time.split(' (')[0]}</td> 
                <td>${hour.precipitation_probability?.toFixed(0) || 0}%</td>
                <td>${hour.precipitation_amount_in?.toFixed(2) || 0.00} in</td>
                <td>${hour.weather_condition || 'N/A'}</td>
            </tr>
        `).join('');

    return `
        <h4>Precipitation Forecast (Next 6 Hours)</h4>
        <table class="modal-table">
            <thead><tr><th>Time</th><th>Chance</th><th>Amount</th><th>Condition</th></tr></thead>
            <tbody>${forecastHtml}</tbody>
        </table>
    `;
}

/** Helper function to build Flood History table */
function buildFloodHistoryTable(data) {
    let eventsHtml = data.slice(0, 5) // Show first 5 events
        .map(event => `
            <tr>
                <td>${new Date(event.date).toLocaleDateString()}</td>
                <td>${event.type || 'N/A'}</td>
                <td>${event.distance_from_query_point_miles?.toFixed(1) || 'N/A'} mi</td>
            </tr>
        `).join('');



    return `
        <h4>Recent Flood History (Nearest 5)</h4>
        <table class="modal-table">
            <thead><tr><th>Date</th><th>Type</th><th>Distance</th></tr></thead>
            <tbody>${eventsHtml}</tbody>
        </table>
    `;
}

/** Helper function to build River Gauge table */
function buildRiverGaugeTable(data) {
    if (!data || data.length === 0) return '';
    let rows = data.slice(0, 5).map(g => `
        <tr>
            <td>${g.site_name}</td>
            <td>${g.gage_height_ft ? g.gage_height_ft.toFixed(2) + ' ft' : 'N/A'}</td>
            <td>${g.discharge_cfs ? g.discharge_cfs.toLocaleString() + ' cfs' : 'N/A'}</td>
        </tr>
    `).join('');
    return `
        <h4>River Gauge Readings (Top 5)</h4>
        <table class="modal-table">
            <thead><tr><th>Site</th><th>Height</th><th>Flow</th></tr></thead>
            <tbody>${rows}</tbody>
        </table>
    `;
}

/** Helper function to build Infrastructure table */
function buildInfrastructureTable(data) {
    if (!data || data.length === 0) return '';
    let rows = data.slice(0, 5).map(i => `
        <tr>
            <td>${i.name}</td>
            <td>${i.category}</td>
            <td>${i.city || 'N/A'}</td>
        </tr>
    `).join('');
    return `
        <h4>Critical Infrastructure (Top 5)</h4>
        <table class="modal-table">
            <thead><tr><th>Name</th><th>Type</th><th>City</th></tr></thead>
            <tbody>${rows}</tbody>
        </table>
    `;
}

/** Helper function to build Land Cover table */
function buildLandCoverTable(data) {
    if (!data) return '';
    // Simplify to major categories for display
    const forest = (data['41'] || 0) + (data['42'] || 0) + (data['43'] || 0);
    const urban = (data['21'] || 0) + (data['22'] || 0) + (data['23'] || 0) + (data['24'] || 0);
    const agriculture = (data['81'] || 0) + (data['82'] || 0);
    const water = (data['11'] || 0) + (data['90'] || 0) + (data['95'] || 0);

    // Calculate total to normalize if needed, but assuming pixels/area counts are large
    const total = Object.values(data).reduce((a, b) => a + b, 0);
    if (total === 0) return '';

    return `
        <h4>Land Cover Summary</h4>
        <table class="modal-table">
            <tr><td>Forest</td><td>${(forest / total * 100).toFixed(1)}%</td></tr>
            <tr><td>Urban/Developed</td><td>${(urban / total * 100).toFixed(1)}%</td></tr>
            <tr><td>Agriculture</td><td>${(agriculture / total * 100).toFixed(1)}%</td></tr>
            <tr><td>Water/Wetlands</td><td>${(water / total * 100).toFixed(1)}%</td></tr>
        </table>
    `;
}

// Helper to calculate percentages on the fly if not present
let landcoverProcessed = false;
function ensureLandcoverProcessed() {
    if (landcoverProcessed) return;
    const source = map.getSource('landcover-data');
    if (!source) return;

    fetch('landcover-data/alabama_landcover.geojson')
        .then(res => res.json())
        .then(data => {
            data.features.forEach(f => {
                const p = f.properties;
                let total = 0;
                // NLCD codes: 11,21,22,23,24,31,41,42,43,52,71,81,82,90,95
                const codes = ['11', '21', '22', '23', '24', '31', '41', '42', '43', '52', '71', '81', '82', '90', '95'];
                codes.forEach(c => total += (parseFloat(p[c]) || 0));

                if (total > 0) {
                    p.perc_forest = ((p['41'] || 0) + (p['42'] || 0) + (p['43'] || 0)) / total * 100;
                    p.perc_urban = ((p['21'] || 0) + (p['22'] || 0) + (p['23'] || 0) + (p['24'] || 0)) / total * 100;
                    p.perc_agriculture = ((p['81'] || 0) + (p['82'] || 0)) / total * 100;
                    p.perc_water = ((p['11'] || 0) + (p['90'] || 0) + (p['95'] || 0)) / total * 100;
                    p.perc_barren = ((p['31'] || 0) + (p['52'] || 0) + (p['71'] || 0)) / total * 100;
                }
            });
            source.setData(data);
            landcoverProcessed = true;
            console.log("Landcover data processed and recalculated.");
        })
        .catch(err => console.error("Error processing landcover data:", err));
}
