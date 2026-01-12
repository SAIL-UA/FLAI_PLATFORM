# **FLAI Platform — Flood Language AI**
### *Bridging Hydrological Data and Actionable Communication*

The **FLAI Platform (Flood Language AI)** is an end-to-end intelligence suite designed to enhance flood-risk communication. By integrating **Neuro-Symbolic AI**, **geospatial intelligence**, and **social sentiment analysis**, FLAI transforms complex hydrological models (e.g., CIROH outputs) into clear, human-centered, and actionable insights.

---

## 🚀 Overview

The platform is organized into **four interconnected core modules**, accessible through a **unified cloud-based interface**:

### 🧠 Knowledge Graph — *The “Brain”*
A Neuro-Symbolic foundation that ingests hydrological model code, documentation, and metadata (the *“Truth Serum”*) to ensure AI responses are technically grounded, interpretable, and auditable.

### 🗺 AI-Powered Map
An interactive geospatial interface enabling users to explore flood risks, hydrological variables, and regional context across space and time.

### 💬 Social Media Analysis
A sentiment and discourse analysis module for monitoring public communication needs and risk perception on platforms such as **Reddit** and **X (Twitter)**.

### 📊 Infographic Generator
An automated engine that converts complex data queries and analytical outputs into **stakeholder-ready visual summaries** and reports.

---

## 🏗 System Architecture

FLAI adopts a **Multi-Module Monolith architecture** deployed on **Microsoft Azure**, balancing modular development with unified system integration.

### **Frontend**
- Streamlit / React  
- Unified, tab-based navigation across modules

### **Backend**
- Python-based services for data ingestion, processing, and reasoning

### **Databases**
- **Neo4j** — Knowledge Graph and GraphRAG operations  
- **Azure Blob Storage** — Hydrological datasets and artifacts

### **Deployment**
- Docker-containerized modules  
- Orchestrated via Azure Virtual Machines

---

## 📂 Repository Structure

```plaintext
FLAI-Platform/
├── core-knowledge-graph/    # Ontology design and GraphRAG logic
├── core-ai-map/             # Geospatial visualization and mapping tools
├── core-social-analytics/   # Social media scraping and NLP pipelines
├── core-infographic-gen/    # Automated visual and report generation
├── shared/                  # Shared utilities, configs, and global styles
├── data/                    # Local data pointers (synced with Azure)
├── docker-compose.yml       # Unified platform orchestration
└── main.py                  # Platform entry point (Unified UI)
```
