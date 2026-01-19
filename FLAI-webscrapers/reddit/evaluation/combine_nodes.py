"""Merge high-similarity node pairs (>=0.80) inside graph.pkl."""

from __future__ import annotations

from pathlib import Path
import pickle

import networkx as nx

GRAPH_PATH = Path(__file__).parent / "graph.pkl"
OUTPUT_GRAPH_PATH = Path(__file__).parent / "graph_combined.pkl"
SIMILARITY_FILE = Path(__file__).parent / "embedding_results" / "0.80.txt"


def load_graph() -> nx.MultiDiGraph:
    with GRAPH_PATH.open("rb") as f:
        graph = pickle.load(f)
    if not isinstance(graph, nx.MultiDiGraph):
        raise TypeError("graph.pkl must contain a networkx.MultiDiGraph.")
    return graph


def load_pairs() -> list[tuple[str, str, float]]:
    pairs: list[tuple[str, str, float]] = []
    with SIMILARITY_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if ">>" in line:
                parts = [part.strip() for part in line.split(">>")]
            else:
                parts = [part.strip() for part in line.split(",", maxsplit=2)]
            if len(parts) != 3:
                raise ValueError(f"Unrecognized similarity line: {line}")
            node_a, node_b, score = parts
            pairs.append((node_a, node_b, float(score)))
    return pairs


def ensure_list(value):
    if value is None:
        return []
    if isinstance(value, list):
        return value
    return [value]


def merge_attributes(graph: nx.MultiDiGraph, target: str, source: str) -> None:
    target_attrs = graph.nodes[target]
    source_attrs = graph.nodes[source]
    for key, src_val in source_attrs.items():
        if key not in target_attrs:
            target_attrs[key] = src_val
            continue

        tgt_val = target_attrs[key]
        if isinstance(tgt_val, list) and isinstance(src_val, list):
            for item in src_val:
                if item not in tgt_val:
                    tgt_val.append(item)
        elif isinstance(tgt_val, list):
            if src_val not in tgt_val:
                tgt_val.append(src_val)
        elif isinstance(src_val, list):
            combined = ensure_list(tgt_val)
            for item in src_val:
                if item not in combined:
                    combined.append(item)
            target_attrs[key] = combined
        elif tgt_val == src_val:
            continue
        else:
            combined = ensure_list(tgt_val)
            if src_val not in combined:
                combined.append(src_val)
            target_attrs[key] = combined


def rewire_edges(graph: nx.MultiDiGraph, target: str, source: str) -> None:
    for predecessor in list(graph.predecessors(source)):
        for _, edge_data in list(graph[predecessor][source].items()):
            graph.add_edge(predecessor, target, **edge_data)

    for successor in list(graph.successors(source)):
        for _, edge_data in list(graph[source][successor].items()):
            graph.add_edge(target, successor, **edge_data)

    graph.remove_node(source)


def merge_nodes(graph: nx.MultiDiGraph, target: str, source: str) -> bool:
    if target == source:
        return False
    if target not in graph or source not in graph:
        return False

    merge_attributes(graph, target, source)
    rewire_edges(graph, target, source)
    return True


def main() -> None:
    graph = load_graph()
    pairs = load_pairs()
    parent: dict[str, str] = {}
    merges = 0

    def find(node: str) -> str:
        while node in parent:
            node = parent[node]
        return node

    for node_a, node_b, _ in pairs:
        root_a = find(node_a)
        root_b = find(node_b)
        if root_a == root_b:
            continue
        if merge_nodes(graph, root_a, root_b):
            parent[root_b] = root_a
            merges += 1

    with OUTPUT_GRAPH_PATH.open("wb") as f:
        pickle.dump(graph, f)

    print(f"Completed {merges} node merges. Saved graph to {OUTPUT_GRAPH_PATH.name}.")


if __name__ == "__main__":
    main()
