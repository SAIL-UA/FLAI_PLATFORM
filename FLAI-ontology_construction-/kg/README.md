# Knowledge Graph Scripts Overview

This folder contains scripts for extracting, classifying, refining, and connecting entities from raw data into a structured ontology-backed knowledge graph.

Refer to `knowledge_graph_workflow.svg` for a high-level visual overview. (Needs updating)

---

## 1. Ontology Summarization

### `1_summarize_ttl.py`

**Purpose**: Summarizes the ontology `.ttl` file into machine- and human-readable formats.

**Input**:
- `../output/refined_flood_ontology.ttl`

**Output**:
- `ontology_hierarchy.json`
- `ontology_relationships.json`
- `ontology_summary.txt`

**Methodology**:
- Parses the `.ttl` ontology and extracts hierarchical relationships and semantic descriptions.
- Outputs both structured JSON (for programmatic use) and a plain-text summary (for LLM prompt development).
- These outputs serve as the foundation for all downstream classification and relationship steps.

---

## 2. Broad Classification (Level 1 Superclasses)

### `2_level1.py`

**Purpose**: Classifies raw data into the 7 top-level ontology classes (Level 1).

**Input**:
- Files in `../data/`
- `ontology_hierarchy.json`

**Output**:
- `level1_internal.json`
- `2_logs.txt`

**Methodology**:
- This step is intentionally separated from the rest of the pipeline because the input is unstructured text (not clean JSON). Handling this format requires custom preprocessing.
- Chunks and parses documents to extract meaningful sentence-level content.
- Uses LLM prompts to assign these content chunks to one of the 7 top-level (Level 1) classes.
- The output (`level1_internal.json`) serves as clean input for the iterative breakdown process.

---

## 3. Iterative Subclass Breakdown

### `3_iterative_breakdown.py`

**Purpose**: Recursively classifies nodes from internal files into child subclasses level by level.

**Input**:
- `level{i}_internal.json` (from previous level)
- `ontology_hierarchy.json`

**Output** (per level):
- `level{i+1}_all.json`
- `level{i+1}_internal.json`
- `level{i+1}_leaf.json`
- `level{i+1}_error.json`
- `3_logs.txt`

**Methodology**:
- Automatically determines the height of the ontology and processes each level in sequence.
- For each class at a given level, if it has children, the system dynamically generates:
  - A prompt listing subclass descriptions
  - A structured JSON schema to guide LLM output
- Each sentence from the previous level is reclassified into child subclasses.
- Tracks full provenance: source file, chunk number, type, etc.
- Produces distinct files for complete results, new internal nodes, leaf nodes, and misclassified entries.

---

## 4. Consolidate and Filter Leaf Entities

### `4_leaves.py`

**Purpose**: Merges all `*_leaf.json` files into a single dataset and filters out low-quality entities.

**Input**:
- All `level*_leaf.json` files
- `ontology_hierarchy.json`

**Output**:
- `all_leaf.json`
- `discarded_leaf.json`
- `4_logs.txt`

**Methodology**:
- Scans the output directory for all valid `*_leaf.json` files.
- Consolidates them into a master list (`all_leaf.json`).
- Applies filters to remove poorly-formed or semantically weak entities.
- Tracks counts and issues in a log file and optionally exports discarded entities for inspection.

---

## 5. Generate Random Sample

### `5_sample.py`

**Purpose**: Generates a reproducible sample of entities for evaluation or relationship prediction.

**Input**:
- `all_leaf.json`

**Output**:
- `sample.json`

**Methodology**:
- Randomly samples a fixed number (`n`) of entity indices.
- Saves this index list to ensure reproducibility across steps and runs.
- Enables consistent downstream comparisons without duplicating logic.

---

## 6. Relationship Prediction (LLM-based)

### `6_prediction.py`

**Purpose**: Uses a language model to infer potential relationships between entity pairs.

**Input**:
- `all_leaf.json`
- `ontology_relationships.json`
- `ontology_hierarchy.json`

**Output**:
- `predicted_relationships.json`
- `6_logs.txt`

**Methodology**:
- Iterates over unique unordered pairs of entities (avoids `(A, B)` and `(B, A)` duplicates).
- For each pair, uses the LLM to infer:
  - Whether a meaningful relationship exists
  - What the relationship is
  - Which entity is the domain and which is the range
- Stores predicted name, description, and direction.
- Logs all API calls and cost estimates.

---

## 7. Relationship Mapping

### `7_relationships.py`

**Purpose**: Converts predictions into structured relationship data for Neo4j.

**Input**:
- `all_leaf.json`
- `predicted_relationships.json`
- `ontology_relationships.json`

**Output**:
- `relationships.json`
- `7_logs.txt`

**Methodology**:
- Aligns predictions with actual entity IDs and validates them against the ontology’s expected relationship types.
- Produces a list of triples (entity1)-[:RELATIONSHIP]->(entity2) formatted for Neo4j ingestion.
- Logs mismatches, duplicates, or unresolved references.

---

## 8. Load into Neo4j

### `8_populate_neo4j.py`

**Purpose**: Loads the ontology, entities, and relationships into a Neo4j graph database.

**Input**:
- `ontology_hierarchy.json`
- `all_leaf.json`
- `relationships.json`

**Setup**:
- Requires a Neo4j Docker container or instance with:
  - Bolt port: `7687`
  - HTTP port: `7474`

**Output**:
- A fully populated Neo4j instance with:
  - Class and subclass nodes
  - Instance-level entities
  - Relationship edges

**Methodology**:
- Translates ontology structure and leaf-level entities into Cypher statements.
- Loads data in batches for scalability.
- Supports visualization via Neo4j Bloom and custom queries for downstream analysis or RAG pipelines.

---

## Utility Scripts

## Utility Scripts and Shared Outputs

### `utils.py`

**Purpose**: Common utility functions for logging, file I/O, OpenAI cost tracking, and helper logic.

**Used In**:
- Steps 2, 3, 4, 6, and 7

---

### Shared Ontology Files

These files are generated once in Step 1 and used in nearly every step thereafter:

- **`ontology_hierarchy.json`**  
    Describes the class hierarchy of the ontology.  
    Used in Steps 2, 3, 4, 6, 7, and 8.

- **`ontology_relationships.json`**  
    Defines valid relationships between ontology classes.  
    Used in Steps 6, 7, and indirectly in structured prompt generation.

- **`ontology_summary.txt`**
    Human readable summary of the ontology hierarchy and relationships.

---

## Notes

- **Logging**: All steps except 1, 5, and 8 produce log files.
- **Modularity**: Each step builds on JSON output from the previous, enabling full transparency and intermediate inspection.
- **Entity Representation**:
  - Only leaf-level entities from `all_leaf.json` become instance nodes in Neo4j.
  - Superclasses and subclasses each appear once in the graph.
- **Prompt Templates**:
  - Generated dynamically based on ontology structure for each class at each level.
  - Ensures alignment between prompts, expected output schema, and ontology design.
- **Why Step 2 is Separate**:
  - Step 2 handles unstructured, messy input documents, while Steps 3 onward rely on structured JSON. This design choice separates preprocessing from iterative classification to improve maintainability and clarity.
