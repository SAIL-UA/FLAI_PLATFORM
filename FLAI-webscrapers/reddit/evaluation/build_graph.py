# Import dependencies
import json
import networkx as nx
import pickle


def build_graph(filepath: str) -> nx.MultiDiGraph:
    # Initialize graph
    graph = nx.MultiDiGraph()

    # Iterate over data
    with open(filepath, "r", encoding="utf-8") as f:
        # Go line by line (jsonl file format)
        for line in f:
            if not line.strip():
                continue
                
            # Load item
            item = json.loads(line)

            # Get consistent metadata
            post_id = item.get("post_id")
            post_title = item.get("post_title")
            comments = item.get("comments")
            theme_id = item.get("theme_id")
            theme_reason = item.get("theme_reason")
            sentiment_id = item.get("sentiment_id")
            sentiment_reason = item.get("sentiment_reason")

            # Iterate over triplets
            for triplet_data in item.get("triplets"):
                # Get triplet data
                triplet = triplet_data["triplet"]
                reason = triplet_data["reason"]

                # Normalize triplet
                subject = str(triplet[0]).strip().lower().replace(" ", "_")
                relationship = str(triplet[1]).strip().upper().replace(" ", "_")
                predicate = str(triplet[2]).strip().lower().replace(" ", "_")

                # Check if triplet is valid
                INVALID = ["", "null", "none", "nan", "n/a", "-", "undefined", "we", "i", "user", "you", "they"]
                if subject in INVALID or relationship in INVALID or predicate in INVALID:
                    print(f"One or more triplet fields are None, empty, or null.")
                    print(f"Subject: {subject}")
                    print(f"Relationship: {relationship}")
                    print(f"Predicate: {predicate}")
                    continue

                # Temporary combining of nodes
                if subject == "flood_insurance":
                    subject = "insurance"
                if predicate == "flood_insurance":
                    predicate = "insurance"
                if relationship == "flood_insurance":
                    relationship = "insurance"

                # Add subject if not already in graph
                if not graph.has_node(subject):
                    graph.add_node(
                        subject, # internal unique identifier
                        post_id=post_id,
                        post_title=post_title,
                        comments=[comments],
                        theme_id=theme_id,
                        theme_reason=theme_reason,
                        sentiment_id=sentiment_id,
                        sentiment_reason=sentiment_reason,
                    )
                else:
                    graph.nodes[subject]["comments"].extend([comments])

                # Add predicate if not already in graph
                if not graph.has_node(predicate):
                    graph.add_node(
                        predicate, # internal unique identifier
                        post_id=post_id,
                        post_title=post_title,
                        comments=[comments],
                        theme_id=theme_id,
                        theme_reason=theme_reason,
                        sentiment_id=sentiment_id,
                        sentiment_reason=sentiment_reason,
                    )
                else:
                    graph.nodes[predicate]["comments"].extend([comments])

                # Check if edge already exists in graph
                edge_exists = False
                if graph.has_edge(subject, predicate):
                    # Iterate over edges
                    for _, edge_data in graph[subject][predicate].items():
                        if edge_data["name"] == relationship:
                            edge_exists = True
                            break
                
                # Add edge only if unique
                if not edge_exists:
                    graph.add_edge(subject, predicate, name=relationship, reason=reason)
                
    return graph


def main():
    # Build graph
    print("Building graph...")
    graph = build_graph(filepath="final_themes_with_sentiment_with_triplets.jsonl")
    print(f"Graph built with {graph.number_of_nodes()} nodes and {graph.number_of_edges()} edges.\n")

    # Print graph
    # print(graph.nodes(data=True))
    # print(graph.edges(data=True))

    # Write graph to file
    print("Writing graph to file...")
    with open("graph.pkl", "wb") as f:
        pickle.dump(graph, f)
    print("Graph written to file.\n")

if __name__ == "__main__":
    main()
