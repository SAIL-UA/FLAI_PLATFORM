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
git clone --recurse-submodules <repository_url>
cd FLAI
# if already cloned without submodules:
git submodule update --init

# Copy configuration (root)
cp .env.example .env
```

**⚠️ Important:** Open `.env` and fill in your API keys (`GOOGLE_API`, `OPENAI_API_KEY`).

### 2. Start the Platform
Run the entire stack in the background. Database creation and seeding for the map happen automatically via the `create-flai-map-db` / `seed-flai-map-db` one-off services.
```bash
docker compose up --build -d
```
*Wait a few minutes for all containers to start.*

### 3. Access the Platform
*   **Main Hub**: [http://localhost/](http://localhost/)
*   **Flood Map**: [http://localhost/map/](http://localhost/map/)
*   **RiskScribe**: [http://localhost/riskscribe/](http://localhost/riskscribe/)

---

## 🧩 Modules & Services

| Module | Port | Description |
| :--- | :--- | :--- |
| **Gateway (Hub)** | `3000` | The central landing page and navigation hub. |
| **Flood Map** | `3001` | Interactive geospatial flood risk visualization. |
| **RiskScribe** | `3002` | Automated flood-risk report generator. |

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
├── riskscribe/                      # Next.js + Python report pipeline (submodule)
├── FLAI-webscrapers/                # Social Media Analysis Pipelines
├── start_all.sh                     # System-wide orchestration script
└── README.md                        # This file
```

## 🏗 System Architecture

FLAI adopts a **Multi-Module Monolith architecture**, balancing modular development with unified system integration.

### **Tech Stack**
*   **Frontend**: Next.js (Gateway, RiskScribe), Vanilla JS (Map)
*   **Backend**: Node.js, Python
*   **Database**: PostGIS (PostgreSQL)
*   **Infrastructure**: Docker, Shell Orchestration
