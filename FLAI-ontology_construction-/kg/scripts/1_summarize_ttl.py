from rdflib import Graph, RDF, RDFS, OWL
from collections import defaultdict
from urllib.parse import urlparse
import json
from typing import List, Dict, Tuple

def uri_to_fragment(uri):
    """Extracts the last part of a URI (after # or /)."""
    return uri.split("#")[-1] if "#" in uri else uri.split("/")[-1]

def get_class_label(g: Graph, uri: str) -> str:
    """Gets the label for a class URI, falling back to fragment if no label exists."""
    label = str(g.value(uri, RDFS.label) or uri_to_fragment(uri))
    # Convert to PascalCase by removing spaces and capitalizing each word
    return ''.join(word[:1].upper() + word[1:] for word in label.split())

def get_class_comment(g: Graph, uri: str) -> str:
    """Gets the comment for a class URI, returning empty string if none exists."""
    comment = g.value(uri, RDFS.comment)
    return str(comment) if comment else ""

def build_hierarchy_tree(g: Graph) -> Dict:
    """Builds a complete hierarchy tree from the ontology."""
    # Collect all classes with their labels and comments
    class_info = {}
    for cls, _, _ in g.triples((None, RDF.type, OWL.Class)):
        label = get_class_label(g, cls)
        comment = get_class_comment(g, cls)
        class_info[label] = {
            "uri": str(cls),
            "description": comment,
            "children": []
        }
    
    # Build parent-child relationships
    parent_child = defaultdict(list)
    child_parent = {}  # Track parent for each child
    for subclass, _, superclass in g.triples((None, RDFS.subClassOf, None)):
        sub_label = get_class_label(g, subclass)
        super_label = get_class_label(g, superclass)
        if sub_label and super_label and sub_label in class_info and super_label in class_info:
            parent_child[super_label].append(sub_label)
            child_parent[sub_label] = super_label
    
    # Build the tree structure
    for parent, children in parent_child.items():
        if parent in class_info:
            class_info[parent]["children"] = sorted(children)
    
    # Find root classes (classes that are not subclasses of any other class)
    all_subclasses = set()
    for children in parent_child.values():
        all_subclasses.update(children)
    
    root_classes = [cls for cls in class_info.keys() if cls not in all_subclasses]
    
    return {
        "roots": sorted(root_classes),
        "classes": class_info,
        "child_parent": child_parent
    }

def determine_level(class_name: str, hierarchy: Dict) -> int:
    """Determines the numeric level of a class based on its position in the hierarchy."""
    level = 1
    current_class = class_name
    
    # Walk up the parent chain to count the depth
    while current_class in hierarchy["child_parent"]:
        current_class = hierarchy["child_parent"][current_class]
        level += 1
    
    return level

def create_hierarchy_json(hierarchy: Dict) -> List[Dict]:
    """Creates the JSON structure with numeric levels and dynamic parent attributes."""
    result = []
    
    for class_name, class_info in hierarchy["classes"].items():
        # Determine numeric level
        level = determine_level(class_name, hierarchy)
        
        # Build ancestry chain
        ancestry = []
        current_class = class_name
        while current_class in hierarchy["child_parent"]:
            parent = hierarchy["child_parent"][current_class]
            ancestry.append(parent)
            current_class = parent
        
        # Reverse to get from root to immediate parent
        ancestry.reverse()
        
        # Check if class has children
        is_parent = len(class_info["children"]) > 0
        
        # Create entry with dynamic parent attributes
        entry = {
            "label": class_name,
            "description": class_info["description"],
            "level": level,
            "is_parent": is_parent
        }
        
        # Add level-based parent attributes
        for i, parent in enumerate(ancestry, 1):
            entry[f"level{i}_parent"] = parent
        
        result.append(entry)
    
    return result

def print_hierarchy_recursive(f, hierarchy: Dict, class_name: str, indent_level: int = 0):
    """Recursively prints the hierarchy with proper indentation."""
    indent = "  " * indent_level
    class_info = hierarchy["classes"][class_name]
    
    # Print current class
    f.write(f"{indent}• {class_name}")
    if class_info["description"]:
        f.write(f": {class_info['description']}")
    f.write("\n")
    
    # Recursively print children
    for child in class_info["children"]:
        print_hierarchy_recursive(f, hierarchy, child, indent_level + 1)

def extract_entities_and_relationships(g: Graph) -> Tuple[List[Dict], List[Dict]]:
    """Extracts entities and their relationships from the ontology."""
    entities = []
    relationships = []
    
    # First pass: collect all classes and their subclasses
    class_hierarchy = defaultdict(list)
    all_classes = set()
    
    # Collect all classes
    for cls, _, _ in g.triples((None, RDF.type, OWL.Class)):
        label = get_class_label(g, cls)
        comment = get_class_comment(g, cls)
        all_classes.add((label, comment))

    # Subclass relationships
    for subclass, _, superclass in g.triples((None, RDFS.subClassOf, None)):
        sub_label = get_class_label(g, subclass)
        super_label = get_class_label(g, superclass)
        if sub_label and super_label:
            class_hierarchy[super_label].append(sub_label)

    # Create entities list
    for label, comment in sorted(all_classes):
        entity = {
            "name": label,
            "description": comment,
            "subclasses": sorted(class_hierarchy.get(label, []))
        }
        entities.append(entity)
    
    # Second pass: collect relationships
    for prop, _, _ in g.triples((None, RDF.type, OWL.ObjectProperty)):
        prop_label = str(g.value(prop, RDFS.label) or uri_to_fragment(prop)).upper().replace(" ", "_")
        prop_comment = get_class_comment(g, prop)
        domain = g.value(prop, RDFS.domain)
        range_ = g.value(prop, RDFS.range)
        
        if domain and range_:
            domain_label = "".join([word[:1].upper() + word[1:] for word in str(g.value(domain, RDFS.label) or uri_to_fragment(domain)).split()])
            range_label = "".join([word[:1].upper() + word[1:] for word in str(g.value(range_, RDFS.label) or uri_to_fragment(range_)).split()])
            
            # Add relationship
            relationship = {
                "name": prop_label,
                "description": prop_comment,
                "domain": domain_label,
                "range": range_label
            }
            relationships.append(relationship)
    
    return entities, relationships

def extract_and_export_ontology(ttl_path: str, txt_output_path: str, hierarchy_output_path: str, relationships_output_path: str):
    # Load TTL ontology
    g = Graph()
    g.parse(ttl_path, format="turtle")

    # Extract entities and relationships
    entities, relationships = extract_entities_and_relationships(g)
    
    # Build complete hierarchy tree
    hierarchy = build_hierarchy_tree(g)

    # === TXT Output ===
    with open(txt_output_path, "w", encoding="utf-8") as f:
        f.write("📘 Ontology Summary\n\n")
        
        # Write hierarchical class structure
        f.write("Class Hierarchy:\n")
        f.write("=" * 50 + "\n")
        
        for root_class in hierarchy["roots"]:
            print_hierarchy_recursive(f, hierarchy, root_class)
            f.write("\n")  # Add spacing between root classes

        # Write relationships
        f.write("\nObject Properties:\n")
        f.write("=" * 50 + "\n")
        for rel in relationships:
            f.write(f"- {rel['name']} ({rel['domain']} → {rel['range']})\n")
            if rel['description']:
                f.write(f"  Description: {rel['description']}\n\n")

    print(f"Ontology summary written to {txt_output_path}")

    # === JSON Hierarchy Output (New Format) ===
    hierarchy_json = create_hierarchy_json(hierarchy)
    with open(hierarchy_output_path, "w", encoding="utf-8") as f:
        json.dump(hierarchy_json, f, indent=2)

    print(f"Ontology hierarchy exported to {hierarchy_output_path}")

    # === JSON Relationships Output ===
    with open(relationships_output_path, "w", encoding="utf-8") as f:
        json.dump(relationships, f, indent=2)

    print(f"Extracted {len(relationships)} relationships")
    print(f"Relationships saved to {relationships_output_path}")

# === Usage ===
if __name__ == "__main__":
    extract_and_export_ontology(
        ttl_path="../../output/final_ontology.ttl",
        txt_output_path="../outputs/ontology_summary.txt",
        hierarchy_output_path="../outputs/ontology_hierarchy.json",
        relationships_output_path="../outputs/ontology_relationships.json"
    )
