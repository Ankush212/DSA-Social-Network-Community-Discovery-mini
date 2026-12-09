# Case Study 07 – Social Network Community Discovery

## Introduction
Academic algorithmic investigation comparing BFS/DFS connected components with Disjoint Set Union (DSU) for discovering communities in a social network.

## Problem Statement
Given V users and undirected friendship edges, identify connected communities. Isolated users are individual communities. Compare static BFS/DFS with incremental DSU.

## Features
- Manual DSU with path compression and union by size
- Manual BFS/DFS with adjacency list
- Incremental friendship additions
- Correctness invariants and tests
- Reproducible benchmarks
- Matplotlib visualizations
- 4-slide PowerPoint

## Algorithms Used
- BFS connected components
- DFS connected components
- DSU with path compression and union by size

## Technology Stack
Python 3.12+, pytest, matplotlib, pandas, psutil, python-pptx

## Project Structure
```
CaseStudy07_SocialNetwork/
  src/ (dsu.py, graph_bfs.py, main.py, graph_visualization.py)
  tests/
  benchmarks/
  results/
  docs/
  presentation/
```

## Installation (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Installation (macOS / Linux)

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt


## Run Project
```powershell
python -m src.main
python -m src.main scenario
```
## macOS / Linux

python3 -m src.main
python3 -m src.main scenario


## Tests
```powershell
python -m pytest -v
```

## Benchmarks
```powershell
python -m benchmarks.benchmark
```

## Visualizations
```powershell
python -c "from src.graph_visualization import draw_components; from src.dsu import DSU; dsu=DSU(8); [dsu.add_friendship(u,v) for u,v in [(0,1),(1,2),(3,4),(5,6)]]; draw_components(8,[(0,1),(1,2),(3,4),(5,6)], dsu.get_communities(),'Social Network Communities','results/graph.png')"
```

## PowerPoint
```powershell
python presentation/create_presentation.py
```

## Example Input/Output
Users 8, friendships (0,1),(1,2),(3,4),(5,6). Communities: {0,1,2}, {3,4}, {5,6}, {7}. Count 4.

## Complexity Comparison
| Algorithm | Time | Space |
|---|---|---|
| DSU init | O(V) | O(V) |
| DSU find/union | O(α(V)) amortized | O(V) |
| BFS/DFS | O(V+E) | O(V+E) |

## Benchmark Results Overview
Raw results in results/benchmark_results.csv; summary in results/benchmark_summary.csv. Median runtime reported over 5 runs for sizes up to 50,000 users.

## Conclusion
DSU is preferable for incremental friendship additions; BFS/DFS for static component discovery.

## Academic Learning Outcomes
- Graph theory and connected components
- DSU, path compression, union by size
- BFS/DFS traversal
- Complexity analysis and benchmarking
