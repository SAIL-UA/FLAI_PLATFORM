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
git clone --recurse-submodules -b riskscribe-platform git@github.com:SAIL-UA/FLAI_PLATFORM.git
cd FLAI_PLATFORM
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
*The first build takes about 10 minutes (RiskScribe installs its Python pipeline). Wait a minute after `up` for the containers to start.*

### 3. Access the Platform
*   **Main Hub**: [http://localhost/](http://localhost/)
*   **Flood Map**: [http://localhost/map/](http://localhost/map/)
*   **RiskScribe**: [http://localhost/riskscribe](http://localhost/riskscribe)

### 4. Try the map → infographic flow
1. Open the map, open the chat (bottom-right), ask *"What is the land cover distribution in Mobile County, Alabama?"*.
2. Click **Build an infographic from this chat →** under the answer. RiskScribe opens with the question prefilled and the chat in a side panel.
3. **Parse request → Continue to Data** (the Knowledge graph evidence card sits under the PostGIS table) → Chart → Story → Layout → Preview → **Generate infographic**.
4. Go back to the map with the **Map** button; the **Infographics** pill lights up when a render is ready and opens the gallery.

### Optional: final decoration step (branch `riskscribe-platform-decoration`)
That branch is identical to `riskscribe-platform` plus `RISKSCRIBE_DECORATE=1` on the `riskscribe` service. With the flag on, every rendered infographic is additionally restyled by the OpenAI image model (`backend/decorate_infographic.py` in RiskScribe, about one extra minute per render); the Preview step then offers a Decorated / Original toggle and PNG + SVG downloads.

### 5. Run the end-to-end checks (optional)
With the stack running:
```bash
cd riskscribe/frontend && npm ci && node scripts/platform-e2e.mjs
```
45 checks: routing, shared database retrieval, a real render, the handoff, the knowledge-graph card, notifications, and layout down to 1024 px.

---

## 🧩 Modules & Services

| Module | Port | Description |
| :--- | :--- | :--- |
| **Gateway (Hub)** | `3000` | The central landing page and navigation hub. |
| **FLAI-Geo: Geospatial Intelligence** | `3001` | Interactive geospatial flood risk visualization. |
| **RiskScribe** | `3002` | Automated flood-risk report generator. |

## 📂 Repository Structure

```plaintext
FLAI/
├── flai-platform/                   # Next.js Gateway (The Hub)
├── AI-ASSIST-MAP/                   # Node.js/Express Geospatial Map
├── riskscribe/                      # Next.js + Python report pipeline (submodule)
├── FLAI-webscrapers/                # Social Media Analysis Pipelines
└── README.md                        # This file
```

## 🏗 System Architecture

FLAI adopts a **Multi-Module Monolith architecture**, balancing modular development with unified system integration.

### **Tech Stack**
*   **Frontend**: Next.js (Gateway, RiskScribe), Vanilla JS (Map)
*   **Backend**: Node.js, Python
*   **Database**: PostGIS (PostgreSQL)
*   **Infrastructure**: Docker, Shell Orchestration
