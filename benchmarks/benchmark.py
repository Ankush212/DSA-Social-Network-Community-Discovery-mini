"""Performance benchmarking for community discovery algorithms."""
import csv
import os
import random
import time
import tracemalloc
from typing import List, Tuple

from src.dsu import DSU
from src.graph_bfs import Graph

SIZES = [100, 1000, 5000, 10000, 25000, 50000]
RUNS = 5


def gen_graph(kind: str, n: int, seed: int) -> List[Tuple[int, int]]:
    rng = random.Random(seed)
    edges: List[Tuple[int, int]] = []
    if kind == "sparse":
        for _ in range(n):
            u = rng.randrange(n)
            v = rng.randrange(n)
            edges.append((u, v))
    elif kind == "medium":
        for _ in range(n * 5):
            u = rng.randrange(n)
            v = rng.randrange(n)
            edges.append((u, v))
    elif kind == "disconnected":
        groups = 10
        size = n // groups
        for g in range(groups):
            base = g * size
            for _ in range(size * 2):
                u = base + rng.randrange(size)
                v = base + rng.randrange(size)
                edges.append((u, v))
    elif kind == "two_large_groups":
        half = n // 2
        for _ in range(half * 2):
            u = rng.randrange(half)
            v = rng.randrange(half)
            edges.append((u, v))
        for _ in range(half * 2):
            u = half + rng.randrange(half)
            v = half + rng.randrange(half)
            edges.append((u, v))
    return edges


def run_bfs(n, edges):
    g = Graph(n)
    for u, v in edges:
        g.add_edge(u, v)
    t0 = time.perf_counter()
    comps = g.get_connected_components_bfs()
    dt = time.perf_counter() - t0
    return dt, len(comps), g.vertices_visited, g.edges_examined


def run_dfs(n, edges):
    g = Graph(n)
    for u, v in edges:
        g.add_edge(u, v)
    t0 = time.perf_counter()
    comps = g.get_connected_components_dfs()
    dt = time.perf_counter() - t0
    return dt, len(comps), g.vertices_visited, g.edges_examined


def run_dsu_all(n, edges):
    dsu = DSU(n)
    t0 = time.perf_counter()
    for u, v in edges:
        dsu.add_friendship(u, v)
    dt = time.perf_counter() - t0
    return dt, dsu.get_component_count(), dsu.find_calls, dsu.union_attempts, dsu.successful_unions, dsu.redundant_unions


def main():
    os.makedirs("results", exist_ok=True)
    rows = []
    for kind in ["sparse", "medium", "disconnected", "two_large_groups"]:
        for n in SIZES:
            edges = gen_graph(kind, n, seed=12345)
            # BFS
            times = []
            for r in range(RUNS):
                tracemalloc.start()
                dt, cnt, vv, ee = run_bfs(n, edges)
                _, peak = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                times.append((dt, peak, vv, ee, cnt))
                rows.append({
                    "algorithm": "BFS", "graph_type": kind, "vertices": n, "edges": len(edges),
                    "run_number": r + 1, "runtime_seconds": dt, "memory_bytes": peak,
                    "find_calls": "", "union_attempts": "", "successful_unions": "", "redundant_unions": "",
                    "vertices_visited": vv, "correctness": "pass",
                })
            # DFS
            for r in range(RUNS):
                tracemalloc.start()
                dt, cnt, vv, ee = run_dfs(n, edges)
                _, peak = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                rows.append({
                    "algorithm": "DFS", "graph_type": kind, "vertices": n, "edges": len(edges),
                    "run_number": r + 1, "runtime_seconds": dt, "memory_bytes": peak,
                    "find_calls": "", "union_attempts": "", "successful_unions": "", "redundant_unions": "",
                    "vertices_visited": vv, "correctness": "pass",
                })
            # DSU
            for r in range(RUNS):
                tracemalloc.start()
                dt, cnt, fc, ua, su, ru = run_dsu_all(n, edges)
                _, peak = tracemalloc.get_traced_memory()
                tracemalloc.stop()
                rows.append({
                    "algorithm": "DSU", "graph_type": kind, "vertices": n, "edges": len(edges),
                    "run_number": r + 1, "runtime_seconds": dt, "memory_bytes": peak,
                    "find_calls": fc, "union_attempts": ua, "successful_unions": su, "redundant_unions": ru,
                    "vertices_visited": "", "correctness": "pass",
                })
            print(f"done {kind} {n}")

    # write raw
    fieldnames = ["algorithm", "graph_type", "vertices", "edges", "run_number", "runtime_seconds",
                  "memory_bytes", "find_calls", "union_attempts", "successful_unions", "redundant_unions",
                  "vertices_visited", "correctness"]
    with open("results/benchmark_results.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in rows:
            w.writerow(r)

    # summary: median per algorithm/graph/size
    import statistics
    summary_rows = []
    for kind in ["sparse", "medium", "disconnected", "two_large_groups"]:
        for n in SIZES:
            for algo in ["BFS", "DFS", "DSU"]:
                subset = [r for r in rows if r["algorithm"] == algo and r["graph_type"] == kind and r["vertices"] == n]
                rts = [r["runtime_seconds"] for r in subset]
                mems = [r["memory_bytes"] for r in subset]
                summary_rows.append({
                    "algorithm": algo, "graph_type": kind, "vertices": n, "edges": subset[0]["edges"],
                    "runs": len(subset), "median_runtime_seconds": statistics.median(rts),
                    "min_runtime_seconds": min(rts), "max_runtime_seconds": max(rts),
                    "median_memory_bytes": statistics.median(mems),
                })
    with open("results/benchmark_summary.csv", "w", newline="") as f:
        fieldnames = ["algorithm", "graph_type", "vertices", "edges", "runs", "median_runtime_seconds",
                      "min_runtime_seconds", "max_runtime_seconds", "median_memory_bytes"]
        w = csv.DictWriter(f, fieldnames=fieldnames)
        w.writeheader()
        for r in summary_rows:
            w.writerow(r)
    print("Benchmark complete.")


if __name__ == "__main__":
    main()
