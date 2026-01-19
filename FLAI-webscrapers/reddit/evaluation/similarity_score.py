"""Generate pairwise embedding similarity reports from Milvus."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from pymilvus import Collection, connections

# --- Constants ---
MILVUS_HOST = "127.0.0.1"
MILVUS_PORT = "19530"
COLLECTION_NAME = "reddit_graph_nodes"
THRESHOLDS = [0.40, 0.50, 0.60, 0.70, 0.80, 0.90]
OUTPUT_DIR = Path(__file__).parent / "embedding_results"


def connect_collection() -> Collection:
    connections.connect(alias="default", host=MILVUS_HOST, port=MILVUS_PORT)
    collection = Collection(COLLECTION_NAME)
    collection.load()
    return collection


def fetch_embeddings(collection: Collection) -> tuple[list[str], np.ndarray]:
    total = collection.num_entities
    if total == 0:
        raise RuntimeError("No embeddings found in Milvus collection.")

    records = collection.query(
        expr="",
        output_fields=["node_id", "node_name", "embedding"],
        limit=total,
    )
    if len(records) != total:
        raise RuntimeError("Failed to fetch all embeddings from Milvus.")

    records.sort(key=lambda row: row["node_id"])
    names = [row["node_name"] for row in records]
    vectors = np.array([row["embedding"] for row in records], dtype=np.float32)
    return names, vectors


def compute_pairs(names: list[str], vectors: np.ndarray) -> dict[float, list[tuple[str, str, float]]]:
    similarities = vectors @ vectors.T
    results = {thr: [] for thr in THRESHOLDS}

    thresholds_sorted = sorted(THRESHOLDS)
    n = len(names)
    for i in range(n):
        for j in range(i + 1, n):
            score = float(similarities[i, j])
            for thr in thresholds_sorted:
                if score >= thr:
                    results[thr].append((names[i], names[j], score))
                else:
                    break
    return results


def write_results(pairs: dict[float, list[tuple[str, str, float]]]) -> None:
    OUTPUT_DIR.mkdir(exist_ok=True)
    for threshold, entries in pairs.items():
        entries.sort(key=lambda item: item[2])
        file_path = OUTPUT_DIR / f"{threshold:.2f}.txt"
        with file_path.open("w", encoding="utf-8") as f:
            for node_a, node_b, score in entries:
                f.write(f"{node_a} >> {node_b} >> {score:.6f}\n")


def main() -> None:
    collection = connect_collection()
    names, vectors = fetch_embeddings(collection)
    pairs = compute_pairs(names, vectors)
    write_results(pairs)
    print(f"Wrote similarity results to `{OUTPUT_DIR}`.")


if __name__ == "__main__":
    main()
