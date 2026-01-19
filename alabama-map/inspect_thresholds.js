import fetch from 'node-fetch';

async function fetchThresholds() {
    try {
        console.log("Fetching Alabama gauges metadata...");
        const response = await fetch('https://api.water.noaa.gov/nwps/v1/gauges?state=AL');
        const data = await response.json();

        const gauges = data.gauges || [];
        console.log(`Found ${gauges.length} gauges. Showing thresholds for the first 5 with forecast data:`);

        let count = 0;
        for (const gauge of gauges) {
            // Check if it has forecast capability (pedts.forecast) like server.js does, 
            // or just check if it has flood categories defined.
            if (gauge.flood && gauge.flood.categories) {
                const cats = gauge.flood.categories;
                const name = gauge.name;
                const stream = gauge.stream || "Unknown Stream";

                console.log(`\nSite: ${name} (${stream})`);
                console.log(`  - Action Stage:   ${cats.action ? cats.action.stage + ' ft' : 'N/A'}`);
                console.log(`  - Minor Flood:    ${cats.minor ? cats.minor.stage + ' ft' : 'N/A'}`);
                console.log(`  - Moderate Flood: ${cats.moderate ? cats.moderate.stage + ' ft' : 'N/A'}`);
                console.log(`  - Major Flood:    ${cats.major ? cats.major.stage + ' ft' : 'N/A'}`);

                count++;
                if (count >= 5) break;
            }
        }
    } catch (error) {
        console.error("Error:", error);
    }
}

fetchThresholds();
