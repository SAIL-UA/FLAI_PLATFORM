# **FLAI Platform — Flood Language AI**
### *Bridging Hydrological Data and Actionable Communication*

The **FLAI Platform (Flood Language AI)** is an end-to-end intelligence suite designed to enhance flood-risk communication. By integrating **Neuro-Symbolic AI**, **geospatial intelligence**, and **social sentiment analysis**, FLAI transforms complex hydrological models into clear, human-centered, and actionable insights.

---

## 🚀 Getting Started

Follow these steps to run the full platform on a new machine.

### Prerequisites
*   **Docker Desktop** (Must be running)
*   **Git**

### 1. Clone & Configure
```bash
git clone <repository_url>
cd FLAI

# Copy configuration (root)
cp .env.example .env
```

**⚠️ Important:** Open `.env` and fill in your API keys (`GOOGLE_API`, `OPENAI_API_KEY`).

### 2. Start the Platform
Run the entire stack in the background.
```bash
docker compose up --build -d
```
*Wait a few minutes for all containers to start.*

### 3. Initialize Data (One-Time Setup)
Run these commands to set up the database and populate it with data.

**Step A: Create Database & Schema**
This command creates the database structure (tables for flood events, gauges, infrastructure).
```bash
# 1. Create the flood_story_db if it doesn't exist
docker compose exec postgres psql -U postgres -c "CREATE DATABASE flood_story_db;" || true

# 2. Apply the database schema (Run both SQL files)
cat AI-ASSIST-MAP/AI_assistance_map/collected_data_db/database.sql AI-ASSIST-MAP/AI_assistance_map/collected_data_db/update_schema.sql | docker exec -i flai_postgres psql -U postgres -d ciroh
```

**Step B: Populate Map Data**
This loads the river gauges, infrastructure, and land cover data into the system.
```bash
docker exec -it alabama-map /bin/bash -c ".venv/bin/python3 AI_assistance_map/collected_data_db/populate_db.py"
```

### Step C: Populate Knowledge Graph
Populate the Neo4j database with the ontology and knowledge graph data.
**Note:** Data is now persisted in a Docker volume (`neo4j_data`), so you only need to run this once (unless you reset the volume).

```bash
# 1. Enter the scripts directory
cd FLAI-ontology_construction-/kg/scripts

# 2. Run the population script
python3 8_populate_neo4j.py

# 3. Return to root
cd ../../..
```

### 4. Access the Platform
*   **Main Hub**: [http://localhost](http://localhost)
*   **Flood Map**: [http://localhost/map/](http://localhost/map/)
*   **Infographics**: [http://localhost/infographics/](http://localhost/infographics/)
*   **Knowledge Graph**: [http://localhost/knowledgeGraph/browser](http://localhost/knowledgeGraph/browser)

### Infographics frontend: development with hot reload (no Docker rebuild)

To see changes in the Infographics app without rebuilding the frontend image each time:

1. **Start the platform in dev mode** (uses Vite dev server for the Infographics frontend):
   ```bash
   docker compose -f docker-compose.yml -f docker-compose.dev.yml up --build
   ```
2. Open **http://localhost/infographics/** as usual.
3. Edit files in `AI_powered_infographic_generator/Frontend/src` — the page will hot-reload.

The dev override runs the Infographics frontend in dev mode with the source folder mounted, and nginx proxies to the dev server (port 5173) instead of the static build (4173).

---

## 🧩 Modules & Services

| Module | Port | Description |
| :--- | :--- | :--- |
| **Gateway (Hub)** | `3000` | The central landing page and navigation hub. |
| **Flood Map** | `3001` | Interactive geospatial flood risk visualization. |
| **Infographics** | `5173` | Automated visual report generator. |
| **Knowledge Graph** | `7474` | Neo4j browser for querying the ontology. |

### **Social Monitor Setup**
The Social Monitor comes with pre-computed embeddings for the dataset.

**To re-generate or update embeddings** (requires OpenAI API Key):
1.  Run the embedding script:
    ```bash
    cd flai-platform
    npx tsx scripts/embed_posts.ts
    ```
    *   *Input*: `FLAI-webscrapers/reddit/scraped_comments/*.json` & `final_themes_with_sentiment.jsonl`
    *   *Output*: `flai-platform/data/posts_embeddings.json`

2.  **Environment Variables**: Ensure `OPENAI_API_KEY` is set in the root `.env` file.

---

## 📂 Repository Structure

```plaintext
FLAI/
├── flai-platform/                   # Next.js Gateway (The Hub)
├── AI-ASSIST-MAP/                   # Node.js/Express Geospatial Map
├── AI_powered_infographic_generator/# React + FastAPI Infographic Engine
├── FLAI-ontology_construction-/     # Neo4j Ontology & Python Logic
├── FLAI-webscrapers/                # Social Media Analysis Pipelines
├── start_all.sh                     # System-wide orchestration script
└── README.md                        # This file
```

## 🏗 System Architecture

FLAI adopts a **Multi-Module Monolith architecture**, balancing modular development with unified system integration.

### **Tech Stack**
*   **Frontend**: Next.js (Gateway), React (Infographics), Vanilla JS (Map)
*   **Backend**: Node.js, Python, FastAPI
*   **Database**: Neo4j (Graph), Local JSON Stores
*   **Infrastructure**: Docker, Shell Orchestration

---

## 🧠 Knowledge Graph Queries

Once you access the **Knowledge Graph** module at `http://localhost/knowledgeGraph/browser`, try running these Cypher commands to explore the ontology:

**1. Visualize the Schema**
```cypher
CALL db.schema.visualization()
```

**2. Explore Ontology Hierarchy**
```cypher
MATCH (parent)<-[:SUBCLASS_OF]-(child)
RETURN parent.label, child.label, child.level
LIMIT 50
```

**3. Find Data Nodes**
```cypher
MATCH (n)
WHERE n.description IS NOT NULL
RETURN n.label, n.description
LIMIT 25
```
