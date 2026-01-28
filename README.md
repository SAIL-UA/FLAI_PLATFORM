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

### Quick Start
1.  **Run the Unified Startup Script**:
    ```bash
    ./start_all.sh # Non-Windows Users
    ```
    or, for **WindowsOS users**:
    ```bash
    ./start_all_windows.sh # WindowsOS compatible
    ```
    *This script effectively:*
    *   Checks for Docker and starts it if needed.
    *   Starts the **Neo4j Knowledge Graph** container.
    *   Launches the **Live Flood Map** service.
    *   Launches the **Infographic Generator** service.
    *   Launches the **FLAI Gateway** (Hub).

2.  **Access the Platform**:
    *   Open your browser to **[http://localhost:3000](http://localhost:3000)**

---

## 🧩 Modules & Services

| Module | Port | Description |
| :--- | :--- | :--- |
| **Gateway (Hub)** | `3000` | The central landing page and navigation hub. |
| **Flood Map** | `3001` | Interactive geospatial flood risk visualization. |
| **Infographics** | `5173` | Automated visual report generator. |
| **Knowledge Graph** | `7474` | Neo4j browser for querying the ontology. |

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

Once you access the **Knowledge Graph** module at `http://localhost:7474`, try running these Cypher commands to explore the ontology:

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