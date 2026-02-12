# **FLAI Platform — Flood Language AI**
### *Bridging Hydrological Data and Actionable Communication*

The **FLAI Platform (Flood Language AI)** is an end-to-end intelligence suite designed to enhance flood-risk communication. By integrating **Neuro-Symbolic AI**, **geospatial intelligence**, and **social sentiment analysis**, FLAI transforms complex hydrological models into clear, human-centered, and actionable insights.

---

## 🚀 Getting Started

The entire platform ecosystem (Gateway, Map, Infographics, Knowledge Graph) can be launched with a single command.

### Prerequisites
*   **Docker Desktop** (Must be installed; the script will auto-launch it)
*   **Node.js** (v18+)
*   **Python** (v3.10+)

### Environment variables
Set environment variables before running the platform:
*   **In the `prod` directory (root):** Copy `.env.example` to `.env` and fill in the values (e.g. `GOOGLE_API`, `OPENAI_API_KEY`).
*   **In the `AI-ASSIST-MAP` directory:** Copy `.env.example` to `.env` and fill in the values (e.g. `GOOGLE_API`).

Each directory has its own `.env.example`; use it as the template for that directory's `.env`.

### Startup (single Docker Compose + nginx)

To run the full stack behind nginx with path-based routing (single entry at port 80):

1.  **From the `prod` directory**:
    ```bash
    docker compose up --build
    ```
    Or in the background: `docker compose up -d --build`

2.  **Access the Platform**:
    *   Open your browser to **http://localhost** (or http://localhost:80)
    *   Gateway (hub): `/`
    *   Flood Map: `/map/`
    *   Infographics: `/infographics/`
    *   Knowledge Graph: `/knowledgeGraph/browser`

3.  **If Postgres already had data**: The Infographics backend needs the database `flood_story_db`. It is created automatically on first Postgres init. If you had an existing Postgres volume, create it manually:
    ```bash
    docker compose exec postgres psql -U postgres -c "CREATE DATABASE flood_story_db;"
    ```

4.  **Populate Map Data (Crucial for AI Assistant)**: To enable the Map's AI to answer questions about river gauges and infrastructure, populate the database:
    ```bash
    docker exec -it alabama-map /bin/bash -c ".venv/bin/python3 AI_assistance_map/collected_data_db/populate_db.py"
    ```

5.  **Container name conflicts**: If you see "The container name ... is already in use", stop and remove the conflicting containers (e.g. from a previous run or from FLAI-ontology_construction-), then run compose again:
    ```bash
    docker stop postgres flai_ontology_knowledge_graph 2>/dev/null; docker rm postgres flai_ontology_knowledge_graph 2>/dev/null
    docker compose up --build
    ```
    Or tear down the whole prod stack and start fresh: `docker compose down` then `docker compose up --build`.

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

2.  **Environment Variables**: Ensure `OPENAI_API_KEY` is set in `flai-platform/.env.local`.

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
