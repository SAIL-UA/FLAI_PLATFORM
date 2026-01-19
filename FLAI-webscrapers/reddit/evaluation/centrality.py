# Import dependencies
import json
import networkx as nx
import pickle

# Constants
OUTPUT_FILE = "centrality_analysis.txt"
GRAPH_FILE = "graph.pkl"


def load_graph(filepath: str) -> nx.MultiDiGraph:
    # Load graph
    with open(filepath, "rb") as f:
        graph = pickle.load(f)
    return graph


def print_top_nodes(title, metric_dict, file = OUTPUT_FILE):
    with open(file, "a", encoding="utf-8") as f:
        f.write(f"\n=== Top 5 Nodes by {title} ===\n")
        top5 = sorted(metric_dict.items(), key=lambda x: x[1], reverse=True)[:5]
        for node, value in top5:
            f.write(f"\t* {node}: {value:.6f}\n")


def centrality_analysis(graph: nx.MultiDiGraph):
    # ----------------------------------------------
    # PageRank: measures *global influence*
    # ----------------------------------------------
    # A node is important if it is pointed to by other important nodes.
    # Great for identifying key themes, central events, and widely referenced entities.
    pagerank = nx.pagerank(graph)
    print_top_nodes("PageRank (global influence)", pagerank)

    # # ----------------------------------------------
    # # Betweenness Centrality: measures *bridges* / *connectors*
    # # ----------------------------------------------
    # # Nodes with high betweenness lie on many shortest paths.
    # # This finds bottlenecks, topic connectors, and cross-theme linking nodes.
    # betweenness = nx.betweenness_centrality(graph)
    # print_top_nodes("Betweenness (bridges/connectors)", betweenness)

    # # ----------------------------------------------
    # # Degree Centrality: measures *direct connectivity*
    # # ----------------------------------------------
    # # Counts how many edges touch each node (normalized).
    # # High degree means a frequently mentioned or highly connected node.
    # degree = nx.degree_centrality(graph)
    # print_top_nodes("Degree (direct connectivity)", degree)

    # # ----------------------------------------------
    # # Closeness Centrality: measures *reachability*
    # # ----------------------------------------------
    # # A node is central if it can reach all other nodes with minimal steps.
    # # Useful for spotting nodes that act as efficient spreaders of information.
    # closeness = nx.closeness_centrality(graph)
    # print_top_nodes("Closeness (reachability)", closeness)


def frequency_analysis(filepath: str, sentiments: list[int]):
    # Seen nodes container
    nodes_dict = {}
    total_nodes = 0

    # # Iterate over data
    with open(filepath, "r", encoding="utf-8") as f:
        # Go line by line (jsonl file format)
        for line in f:
            if not line.strip():
                continue
                
            # Load item
            item = json.loads(line)

            # Check if correct sentiment level
            sentiment_id = item.get("sentiment_id")
            if sentiment_id not in sentiments:
                continue

            # Iterate over triplets
            for triplet_data in item.get("triplets"):
                # Get triplet data
                triplet = triplet_data["triplet"]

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

                # Update the seen nodes
                nodes_dict[subject] = nodes_dict.get(subject, 0) + 1
                nodes_dict[predicate] = nodes_dict.get(predicate, 0) + 1
                total_nodes += 1

    # Sort nodes by frequency (highest to lowest)
    sorted_nodes = dict(sorted(nodes_dict.items(), key=lambda x: x[1], reverse=True))
    print_top_nodes(title="Frequency", metric_dict=sorted_nodes)

    # Remove invalid nodes
    INVALID = ["", "null", "none", "nan", "n/a", "-", "undefined", "we", "i", "user", "you", "they"]
    filtered_nodes = {node: count for node, count in sorted_nodes.items() if node not in INVALID}

    # Return top 5 nodes
    return total_nodes, list(filtered_nodes.items())[:5]


def get_sentiment_graph(graph: nx.MultiDiGraph, sentiments: list[int]) -> nx.MultiDiGraph:
    # Get sentiment graph
    sentiment_graph = graph.subgraph([
        node_id
        for node_id, attrs in graph.nodes(data=True)
        if attrs.get("sentiment_id") in sentiments
    ]).copy()
    return sentiment_graph


def get_comments_for_nodes(graph: nx.MultiDiGraph, nodes: list[tuple[str, int]], total_nodes: int) -> list[str]:
    # Get comments for nodes
    output = []
    for node_name, count in nodes:
        output.append({
            "node_name": node_name,
            "node_count": count,
            "total_nodes": total_nodes,
            "node_percentage": round(count / total_nodes * 100, 4),
            "comments_count": 0,
            "comments": []
        })
        for comment in graph.nodes[node_name].get("comments"):
            if comment.lower().strip() not in output[-1]["comments"]:
                output[-1]["comments"].append(comment.lower().strip())

        output[-1]["comments_count"] = len(output[-1]["comments"])

    return output


def analyze_graph(graph: nx.MultiDiGraph):
    # Clear output file
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("Centrality Analysis\n")
        f.write("===================\n")
        f.write("\n")

    # Declare sentiment groups
    sentiments = [
        [1, 2],
        [3],
        [4, 5]
    ]

    # Centrality analysis on whole graph
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write("\n ===== Centrality analysis on whole graph =====\n")
    # centrality_analysis(graph)
    top_nodes = frequency_analysis(filepath="final_themes_with_sentiment_with_triplets.jsonl", sentiments=[item for sublist in sentiments for item in sublist]
)
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write("\n ===== Completed centrality analysis on whole graph =====\n")

    # Centrality analysis on each sentiment
    length = len(sentiments)
    with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
        f.write("\n ===== Centrality analysis on each sentiment =====\n")

    for i, sentiment in enumerate(sentiments):
        with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
            f.write(f"\n ===== Sentiment Category ({i+1}/{length}): Sentiment IDs: ({", ".join(map(str, sentiment))}) =====\n")

        # Graph centrality analysis
        # sentiment_graph = get_sentiment_graph(graph, sentiment)
        # centrality_analysis(sentiment_graph)

        # Frequency analysis
        total_nodes, top_nodes = frequency_analysis(filepath="final_themes_with_sentiment_with_triplets.jsonl", sentiments=sentiment)
        
        # Get all comments for the top nodes
        comments = get_comments_for_nodes(graph=graph, nodes=top_nodes, total_nodes=total_nodes)

        # Output comments to file
        with open(f"sentiments_{"_".join(map(str, sentiment))}_comments.json", "w", encoding="utf-8") as f:
            json.dump(comments, f, indent=4)

        with open(OUTPUT_FILE, "a", encoding="utf-8") as f:
            f.write(f"\n ===== Completed centrality analysis on sentiment ({i+1}/{length}) =====\n")


def main():
    # Load graph
    graph = load_graph(filepath=GRAPH_FILE)

    # Analyze graph
    analyze_graph(graph)

    # Summary instructions
    print("For the summary, attach the comments.json files for each sentiment category into ChatGPT and ask it to summarize the comments for each sentiment category in a raw markdown output format.")
    print("Then, attach the summary to the summary.md file.")


# If not imported as module, run main
if __name__ == "__main__":
    main()
