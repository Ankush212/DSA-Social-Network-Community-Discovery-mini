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

## System Architecture & End-to-End Flow

```mermaid
flowchart TD
    A["Input: Users (V) & Friendships (E)"] --> B["Entry Point (src/main.py)"]
    B --> C{"Algorithm Selection"}
    C -->|"Static Discovery"| D["Adjacency List (src/graph_bfs.py)"]
    D --> E["BFS / DFS Traversal"]
    C -->|"Incremental Updates"| F["DSU (src/dsu.py): Path Compression + Union by Size"]
    F --> G["add_friendship(u, v) & get_communities()"]
    E --> H["Detected Communities & Connectivity"]
    G --> H
    H --> I["CLI Output (src/main.py)"]
    H --> J["Graph Plot (src/graph_visualization.py -> results/graph.png)"]
    H --> K["Benchmarks (benchmarks/benchmark.py -> results/*.csv)"]
    H --> L["Slides (presentation/create_presentation.py)"]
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

## Screenshots
Pytest output showing 20 passed

<img width="1122" height="913" alt="image" src="https://github.com/user-attachments/assets/f997839e-9349-44f1-adb5-1be90b67c892" />

Initial friendship input

<img width="1122" height="257" alt="image" src="https://github.com/user-attachments/assets/bf3cc23b-0f02-4df6-ba2f-c2cac7ef10dc" />

<img width="1122" height="587" alt="image" src="https://github.com/user-attachments/assets/404b184b-4471-45b6-a4f0-f8ad302662dd" />

Communities detected

<img width="878" height="456" alt="image" src="https://github.com/user-attachments/assets/034554f2-464e-49c6-9d48-446e991204a6" />

Connectivity check between users 10

<img width="420" height="506" alt="image" src="https://github.com/user-attachments/assets/980ac447-e8b0-47f2-80a1-5afbb0a627a1" />

Another 10 users 

<img width="605" height="647" alt="image" src="https://github.com/user-attachments/assets/715c5265-b9d1-4953-9293-3f5e43c73d34" />


Generated graph visualization

<img width="715" height="346" alt="image" src="https://github.com/user-attachments/assets/b51dfeb7-ac15-42ab-af07-636cfdbf7b12" />

<img width="959" height="731" alt="image" src="https://github.com/user-attachments/assets/4d154e11-058b-4396-aab1-2be5665c35ed" />
