import csv
import json
import itertools
import glob
import os
from tqdm import tqdm

def build_graph(graph_data):
    n = graph_data["order"]
    edges = graph_data["edges"]

    G = {i: set() for i in range(n)}
    for u, v in edges:
        G[u].add(v)
        G[v].add(u)

    return G

def is_dominating_set(G, subset):
    dominated = set(subset)
    for v in subset:
        dominated.update(G[v])
    return dominated == set(G.keys())

def domination_number(G):
    nodes = list(G.keys())
    n = len(nodes)

    for r in range(1, n + 1):
        for subset in itertools.combinations(nodes, r):
            if is_dominating_set(G, subset):
                return r
    return n

def process_csv(input_file, output_file):
    with open(input_file, newline='', encoding='utf-8') as f:
        total_rows = sum(1 for _ in f) - 1

    with open(input_file, newline='', encoding='utf-8') as infile:
        reader = csv.DictReader(infile)

        fieldnames = reader.fieldnames.copy()
        graph_index = fieldnames.index("graph")

        new_fieldnames = (
            fieldnames[:graph_index] +
            ["gamma"] +
            fieldnames[graph_index:]
        )

        with open(output_file, 'w', newline='', encoding='utf-8') as outfile:
            writer = csv.DictWriter(outfile, fieldnames=new_fieldnames)
            writer.writeheader()

            for row in tqdm(reader, total=total_rows, desc=os.path.basename(input_file)):
                graph_data = json.loads(row["graph"])
                G = build_graph(graph_data)
                gamma = domination_number(G)

                new_row = row.copy()
                new_row["gamma"] = gamma

                writer.writerow(new_row)

def batch_process(input_dir="./graphs", output_dir="./dataset"):
    os.makedirs(output_dir, exist_ok=True)

    files = glob.glob(os.path.join(input_dir, "*.csv"))

    if not files:
        print("No CSV files found.")
        return

    for filepath in files:
        filename = os.path.basename(filepath)
        output_path = os.path.join(output_dir, filename)

        print(f"\nProcessing {filename}...")
        process_csv(filepath, output_path)

    print("\nAll files processed.")

if __name__ == "__main__":
    batch_process()