# FLAI Ontology Construction

## Project Overview
This project implements an automated pipeline for constructing a **Flood Resilience Ontology**. It processes unstructured documents (government reports, plans, etc.) to extract tables, knowledge, and entities, ultimately building and refining a Knowledge Graph (KG) stored in **Neo4j**, with vector search capabilities powered by **Milvus**.

The pipeline is designed to:
1.  **Extract Tables & Text**: Parse unstructured PDFs/Markdown.
2.  **Extract Knowledge**: Identify key concepts related to flood resilience (types of floods, impacts, vulnerability, etc.).
3.  **Generate Competency Questions (CQs)**: Automatically generate questions to guide ontology development.
4.  **Build Ontology**: Create an initial ontology using LLMs and expand it with extracted entities.
5.  **Evaluate**: Structurally evaluate the resulting ontology.

## Project Structure

The project is organized into sequential scripts corresponding to the pipeline steps:

*   **Data & Output**:
    *   `data/`: Input data (Markdown/PDFs).
    *   `output/`: Intermediate and final results (JSON, TTL, logs).
    *   `prompts/`: LLM prompt templates.
    *   `kg/`: Knowledge graph related data.

*   **Pipeline Scripts**:
    *   `main_NO_1_2.py`: **Steps 1 & 2** - Orchestrates Table Extraction (`No_1_1_table_extraction.py`) and Knowledge Extraction (`No_2_knowledge_extraction.py`).
    *   `No_3_develop_CQs.py`: **Step 3** - Generates Competency Questions.
    *   `No_4_entity_extraction_from_CQs.py`: **Step 4** - Extracts entities/properties from CQs.
    *   `No_5_generate_initial_ontology.py`: **Step 5** - Generates the initial OWL ontology (Turtle format).
    *   `No_6_expand_initial_ontology.py`: **Step 6** - Expands the ontology with new entities using embedding similarity.
    *   `No_7_1_generate_entity_from_doc.py`: **Step 7.1** - Generates/Enriches entities from document chunks.
    *   `No_7_2_integrate_new_entity.py`: **Step 7.2** - Integrates these new entities into the ontology.
    *   `No_8_structural_evaluation.py`: **Step 8** - Evaluates the ontology structure (consistency, cycles, depth).

*   **Infrastructure**:
    *   `docker-compose.yml`: Services for **Neo4j** (Graph DB), **Milvus** (Vector DB), **Etcd**, and **Minio**.

## Prerequisites

*   **Python 3.10+**
*   **Docker & Docker Compose**
*   **OpenAI API Key**

## Setup & Installation

1.  **Clone the repository**:
    ```bash
    git clone <repo_url>
    cd FLAI-ontology_construction-
    ```

2.  **Environment Variables**:
    The scripts expect a `.env` file. Note that some scripts look for it in `../Backend/.env`, while others might check locally. It is recommended to create a `.env` in the root directory and ensure the scripts can access it, or adjust the paths in the scripts.
    
    Create a `.env` file with:
    ```env
    OPENAI_API_KEY=sk-...
    # Add other keys if required by Backend/.env
    ```

    *Note: Check `No_5_generate_initial_ontology.py` and others if you need to adjust `load_dotenv` paths.*

3.  **Install Python Dependencies**:
    It is recommended to use a virtual environment to avoid conflicts with system packages:
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    ```

4.  **Start Infrastructure (Neo4j & Milvus)**:
    ```bash
    docker-compose up -d
    ```
    *   **Neo4j UI**: http://localhost:7474 (Auth: `neo4j` / `flai_ontology`)
    *   **Milvus**: Listens on ports 19530 and 9091.

## How to Run

Run the pipeline steps in order:

1.  **Step 1 & 2: Extraction**:
    ```bash
    python main_NO_1_2.py
    ```
    *Parses data from `./data/government`, extracts tables to `./output/tables.json`, and extracts conceptual knowledge.*

2.  **Step 3: Competency Questions**:
    ```bash
    python No_3_develop_CQs.py
    ```

3.  **Step 4: Entity Extraction**:
    ```bash
    python No_4_entity_extraction_from_CQs.py
    ```

4.  **Step 5: Initial Ontology**:
    ```bash
    python No_5_generate_initial_ontology.py
    ```
    *Generates `./output/initial_flood_ontology.ttl`.*

5.  **Step 6: Expand Ontology**:
    ```bash
    python No_6_expand_initial_ontology.py
    ```
    *Refines ontology to `./output/refined_flood_ontology.ttl`.*

6.  **Step 7: Entity Enrichment & Integration**:
    ```bash
    python No_7_1_generate_entity_from_doc.py
    python No_7_2_integrate_new_entity.py
    ```

7.  **Step 8: Evaluation**:
    ```bash
    python No_8_structural_evaluation.py
    ```
    *Checks logical consistency and calculates structural metrics.*

## Notes
- Ensure output directories (`output/`, `kg/`) exist or are created by the scripts (most scripts handle this).
- Monitor `output/` for generated JSON logs and TTL files to verify progress.
