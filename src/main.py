"""Command-line demonstration for Social Network Community Discovery."""
from __future__ import annotations

from src.dsu import DSU
from src.graph_bfs import Graph

from typing import List, Tuple


def _read_int(prompt: str) -> int:
    while True:
        try:
            return int(input(prompt).strip())
        except ValueError:
            print("Invalid integer. Try again.")


def _read_pair() -> tuple[int, int] | None:
    s = input("Enter friendship as 'u v' (or blank to cancel): ").strip()
    if not s:
        return None
    parts = s.split()
    if len(parts) != 2:
        print("Need two integers.")
        return None
    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        print("Invalid integers.")
        return None


def run_scenario() -> None:
    users = 10
    g = Graph(users)
    dsu = DSU(users)
    friendships = [(0, 1), (1, 2), (3, 4), (5, 6), (6, 7)]
    for u, v in friendships:
        g.add_edge(u, v)
        dsu.add_friendship(u, v)
    print("Initial communities (DSU):", dsu.get_communities())
    print("Initial count:", dsu.get_component_count())

    for u, v in [(2, 3), (4, 0), (8, 9)]:
        before = dsu.get_component_count()
        merged = dsu.add_friendship(u, v)
        g.add_edge(u, v)
        after = dsu.get_component_count()
        print(f"Add ({u},{v}): merged={merged}, count {before}->{after}")
        print("Communities:", dsu.get_communities())


def main() -> None:
    print("Social Network Community Discovery")
    users = _read_int("Number of users: ")
    g = Graph(users)
    dsu = DSU(users)
    print("Enter friendships one per line as 'u v'. Empty line to finish.")
    edges: List[Tuple[int, int]] = []
    while True:
        s = input("friendship 'u v' or blank: ").strip()
        if not s:
            break
        parts = s.split()
        if len(parts) != 2:
            print("Need two integers.")
            continue
        try:
            u, v = int(parts[0]), int(parts[1])
        except ValueError:
            print("Invalid integers.")
            continue
        try:
            g.add_edge(u, v)
            dsu.add_friendship(u, v)
            edges.append((u, v))
        except ValueError as e:
            print("Error:", e)

    while True:
        print("\nMenu:")
        print("1. Display communities")
        print("2. Add a friendship")
        print("3. Check if two users are connected")
        print("4. Display community count")
        print("5. Show comparison of algorithms")
        print("6. Generate graph visualization")
        print("7. Exit")
        choice = input("Choice: ").strip()
        if choice == "1":
            print("BFS:", g.get_connected_components_bfs())
            print("DFS:", g.get_connected_components_dfs())
            print("DSU:", dsu.get_communities())
        elif choice == "2":
            pair = _read_pair()
            if pair is None:
                continue
            u, v = pair
            try:
                before = dsu.get_component_count()
                g.add_edge(u, v)
                merged = dsu.add_friendship(u, v)
                edges.append((u, v))
                after = dsu.get_component_count()
                print(f"merged={merged}, count {before}->{after}")
            except ValueError as e:
                print("Error:", e)
        elif choice == "3":
            pair = _read_pair()
            if pair is None:
                continue
            u, v = pair
            try:
                print("connected:", dsu.connected(u, v))
            except ValueError as e:
                print("Error:", e)
        elif choice == "4":
            print("count:", dsu.get_component_count())
        elif choice == "5":
            bfs = g.get_connected_components_bfs()
            dfs = g.get_connected_components_dfs()
            dsu_c = dsu.get_communities()
            print("BFS count:", len(bfs))
            print("DFS count:", len(dfs))
            print("DSU count:", len(dsu_c))
            print("Equivalent partitions:", sorted([sorted(c) for c in bfs]) == sorted([sorted(c) for c in dsu_c]) == sorted([sorted(c) for c in dfs]))
        elif choice == "6":
            try:
                from src.graph_visualization import draw_components
                comps = dsu.get_communities()
                draw_components(users, edges, comps, "Social Network Communities", "results/graph.png")
                print("Saved results/graph.png")
            except Exception as e:
                print("Visualization error:", e)
        elif choice == "7":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    # If invoked as script for scenario, run scenario when arg present
    import sys
    if len(sys.argv) > 1 and sys.argv[1] == "scenario":
        run_scenario()
    else:
        main()
