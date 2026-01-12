# FLAI Platform (Integrated Build)
**Flood Language AI + Alabama Map**

This repository integrates the **FLAI-ontology_construction-** (RAG Pipeline) with the **alabama-map** (Interactive Map & Chat) into a unified platform.

## 📂 Project Structure
- **alabama-map/**: The React/Mapbox web application.
  - Contains the Node.js server and Python AI backend (`get_flood_context.py`).
- **FLAI-ontology_construction-/**: The pipeline for building the Flood Resilience Knowledge Graph.
  - Contains scripts to generate embeddings and populate the vector database.
- **docker-compose.yml**: Orchestrates the entire stack (Web App, Neo4j, Milvus).

## 🚀 Quick Start

### 1. Prerequisites
- Docker & Docker Compose installed.
- Valid `OPENAI_API_KEY` in the `.env` file (already configured in root).

### 2. Start the Platform
Run the following command from the root `FLAI_PLATFORM` directory:
```bash
docker-compose up --build -d
```
This will start:
- **alabama-map** (Web Server): `http://localhost:3001`
- **milvus-standalone** (Vector DB): Port 19530
- **neo4j** (Graph DB): Port 7474

### 3. Access the Application
Open your browser and navigate to:
**[http://localhost:3001](http://localhost:3001)**

## 💬 RAG Chat Assistant
The map application features an AI Chat Assistant (bottom right) powered by GPT-4o and the FLAI Knowledge Graph (RAG).

### Populating the Knowledge Base
*The system has been pre-populated with initial ontology embeddings.*
If you need to re-populate the vector database:
1. Run the embedding script:
   ```bash
   docker exec -w /app/FLAI-ontology_construction-/rag/scripts alabama-map /app/.venv/bin/python3 1_embeddings.py
   ```
2. Load into Milvus:
   ```bash
   docker exec -w /app/FLAI-ontology_construction-/rag/scripts alabama-map /app/.venv/bin/python3 2_milvus_init.py
   ```

## 🧪 Use Cases & Sample Prompts

Here are prompts you can try to test the system's capabilities:

### Use Case 1: Flood Knowledge (RAG)
Ask conceptual questions to leverage the FLAI Ontology. The system will retrieve definitions and relationships from the vector database.
- **"What is flood resilience?"**
- **"What are the different types of flood impacts?"**
- **"Explain the concept of Socioeconomic Vulnerability."**
- **"How can communities prepare for flash floods?"**
- **"What is the difference between pluvial and fluvial flooding?"**

### Use Case 2: Location & Weather Context*
*Note: Requires active API keys for Google Maps/Weather (configured in `.env`).*
- **"What is the weather forecast for Tuscaloosa?"**
- **"Is there any rain expected in Mobile this weekend?"**
- **"Show me the flood risk assessment for Birmingham, AL."**

### Use Case 3: SVI (Social Vulnerability)*
*Note: Requires PostgreSQL database population.*
- **"What is the social vulnerability score for Hale County?"**
