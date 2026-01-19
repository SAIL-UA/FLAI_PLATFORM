#!/bin/bash

# Function to check if Docker is running
check_docker() {
    docker info > /dev/null 2>&1
}

# Check if Docker is running
if ! check_docker; then
    echo "🐳 Docker is not running. Attempting to start Docker Desktop..."
    open -a Docker
    
    echo "⏳ Waiting for Docker to start..."
    # Loop until Docker is ready
    while ! check_docker; do
        sleep 2
        printf "."
    done
    echo ""
    echo "✅ Docker is ready!"
else
    echo "✅ Docker is already running."
fi

# Start the Map Service (Port 3001)
echo "Starting Map Service..."
cd AI-ASSIST-MAP
npm install --silent
npm start &
MAP_PID=$!
cd ..

# Start the Infographics Service (Port 5173)
echo "Starting Infographics Service..."
cd AI_powered_infographic_generator/Frontend
npm install --silent
npm run dev -- --port 5173 &
INFO_PID=$!
cd ../..

# Start Neo4j (Port 7474)
echo "Starting Neo4j Knowledge Graph..."
cd FLAI-ontology_construction-
docker-compose up -d neo4j
cd ..

# Start the Gateway (Port 3000)
echo "Starting FLAI Gateway..."
cd flai-platform
npm run dev

# Cleanup on exit
kill $MAP_PID
kill $INFO_PID
# Optional: Stop Neo4j on exit (commented out to persist data)
# cd FLAI-ontology_construction- && docker-compose stop neo4j
