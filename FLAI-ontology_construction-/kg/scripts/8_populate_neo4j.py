# Import dependencies
import json
from neo4j import GraphDatabase
import uuid

# Connection details
uri = "bolt://localhost:7687" # Default Bolt port
username = "neo4j"
password = "flai_ontology"

# Delete all nodes and relationships: MATCH (n) DETACH DELETE n

# Select all nodes with relationships: MATCH (n)-[r]->(m) RETURN n, r, m

# Declare input files
import os

# Declare input files
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HIERARCHY_FILE = os.path.join(SCRIPT_DIR, "../outputs/ontology_hierarchy.json")
ONTOLOGY_RELATIONSHIPS_FILE = os.path.join(SCRIPT_DIR, "../outputs/ontology_relationships.json")
ENTITY_DATA_FILE = os.path.join(SCRIPT_DIR, "../outputs/all_leaf.json")
MAPPED_RELATIONSHIPS_FILE = os.path.join(SCRIPT_DIR, "../outputs/relationships.json")
RANDOM_SAMPLE_FILE = os.path.join(SCRIPT_DIR, "../outputs/sample.json")

def populate_neo4j(driver, leaf_data, relationship_data, hierarchy_data, ontology_relationships):
    """
    TODO Documentation
    """

    # Delete previous nodes and relationships
    print("Deleting previous nodes and relationships...")
    try:
        query = """
            MATCH (n) DETACH DELETE n
        """
        driver.execute_query(query)
    except Exception as e:
        print(f"Error deleting previous nodes and relationships: {e}")

    print("Complete.\n")
    input("Press Enter to continue...")

    # Create all non leaf nodes
    height = max([item["level"] for item in hierarchy_data if item["is_parent"] == True])
    print(f"Creating non-leaf nodes up to level {height}...")
    for level in range(1, height + 1):
        print(f"Creating {level} level nodes...")
        count = 0
        for item in hierarchy_data:
            if item["level"] == level and item['is_parent'] == True:
                # Create node - MERGE on name only to ensure uniqueness
                query = f"""
                    MERGE (n:`{item["label"]}`)
                    SET n.uuid = COALESCE(n.uuid, $uuid),
                        n.label = $label,
                        n.level = $level,
                        n.description = $description
                """
                try:
                    driver.execute_query(query, {
                        "uuid": str(uuid.uuid4()),
                        "label": item["label"],
                        "level": item["level"],
                        "description": item["description"]
                    })
                    count += 1
                except Exception as e:
                    print(f"Error creating {item['label']} node at level {level}: {e}")
                    continue

                # Create relationship to parent nodes
                if level == 1:
                    continue

                query = f"""
                    MATCH (n:`{item["label"]}`)
                    MATCH (m:{item[f"level{level-1}_parent"]})
                    MERGE (n)-[:SUBCLASS_OF]->(m)
                """
                try:
                    driver.execute_query(query)
                except Exception as e:
                    print(f"Error creating relationship to parent nodes for {item['label']} at level {level}: {e}")
                    continue

        print(f"Created {count} nodes at level {level}.\n")
        input("Press Enter to continue...")

    # Create all leaf nodes
    count = 0
    for i, leaf in enumerate(leaf_data):
        print(f"Creating leaf node {i+1} of {len(leaf_data)}...")
        level = [d['level'] for d in hierarchy_data if d['label'] == leaf['label']][0]
        query = f"""
            MERGE (n:`{leaf["label"]}` {{uuid: $uuid}})
            SET n.label = $label,
                n.level = $level,
                n.uuid = $uuid,
                n.concept = $concept,
                n.description = $description,
                n.information = $information,
                n.source_type = $source_type,
                n.source_file = $source_file,
                n.source_link = $source_link,
                n.source_chunk = $source_chunk
        """
        try:
            driver.execute_query(query, {
                "label": leaf["label"],
                "level": level,
                "uuid": leaf["uuid"],
                "concept": leaf["concept"],
                "description": leaf["description"],
                "information": leaf["information"],
                "source_type": leaf["source_type"],
                "source_file": leaf["source_file"],
                "source_link": leaf["source_link"],
                "source_chunk": leaf["source_chunk"]
            })
        except Exception as e:
            print(f"Error creating leaf node: {e}")
            continue

        # Create relationship to parent node
        query = f"""
            MATCH (n:`{leaf["label"]}` {{uuid: $uuid}})
            MATCH (m:`{leaf["parent_label"]}`)
            MERGE (n)-[:SUBCLASS_OF]->(m)
        """
        try:
            driver.execute_query(query,
                {
                    "uuid": leaf["uuid"],
                })
        except Exception as e:
            print(f"Error creating relationship to parent node for {leaf['label']}: {e}")
            continue
        count += 1
    print(f"Created {count} leaf nodes.\n")
    input("Press Enter to continue...")

    # Create relationships between leaf nodes
    print("Creating relationships between leaf nodes...")
    count = 0
    for i, item in enumerate(relationship_data):
        relationship_name = item["relationship"].strip()
        relationship_description = [rel["description"] for rel in ontology_relationships if rel["name"] == relationship_name][0]
        print(f"Creating relationship {i+1} of {len(relationship_data)}...")
        query = f"""
            MATCH (n {{uuid: $domain_uuid}})
            MATCH (m {{uuid: $range_uuid}})
            MERGE (n)-[:`{relationship_name}` {{description: $description}}]->(m)
        """
        try:
            driver.execute_query(query, {
                "domain_uuid": item["domain_id"],
                "range_uuid": item["range_id"],
                "description": relationship_description
            })
            count += 1
        except Exception as e:
            print(f"Error creating relationship between leaf and superclass: {e}")
            continue
    print(f"Created {count} relationships between leaf nodes.\n")
    
    # Results
    print(f"\n====== Results ======\n")
    print("Graph available at http://localhost:7474/browser/")
    print(f"Username: {username}")
    print(f"Password: {password}")
    
if __name__ == "__main__":
    # Create driver
    driver = GraphDatabase.driver(uri, auth=(username, password))

    # Load files
    # with open(RANDOM_SAMPLE_FILE, 'r') as f:
    #     random_sample = json.load(f)
    with open(HIERARCHY_FILE, 'r') as f:
        hierarchy_data = json.load(f)
    with open(ENTITY_DATA_FILE, 'r') as f:
        leaf_data = json.load(f)
        # entity_data = [tmp[i] for i in random_sample]
    with open(MAPPED_RELATIONSHIPS_FILE, 'r') as f:
        relationship_data = json.load(f)
    with open(ONTOLOGY_RELATIONSHIPS_FILE, 'r') as f:
        ontology_relationships = json.load(f)

    # Stats
    print(f"\n====== Expected Stats ======\n")
    print(f"Number of superclass nodes: {len([item for item in hierarchy_data if item['level'] == 'superclass'])}")
    print(f"Number of subclass nodes: {len([item for item in hierarchy_data if item['level'] == 'subclass'])}")
    print(f"Number of entity nodes: {len(leaf_data)}")
    print(f"Number of relationships between entity nodes: {len(relationship_data)}\n\n")

    # Populate Neo4j
    populate_neo4j(driver=driver, leaf_data=leaf_data, relationship_data=relationship_data, hierarchy_data=hierarchy_data, ontology_relationships=ontology_relationships)

    # Close driver
    driver.close()

