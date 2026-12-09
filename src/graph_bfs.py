"""Undirected graph with BFS and DFS connected component discovery."""
from __future__ import annotations

from collections import deque
from typing import Dict, List, Set


class Graph:
    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("Number of users must be non-negative")
        self.n = n
        self.adj: List[List[int]] = [[] for _ in range(n)]
        self.vertices_visited = 0
        self.edges_examined = 0

    def _validate(self, v: int) -> None:
        if not isinstance(v, int) or isinstance(v, bool):
            raise ValueError("User id must be an integer")
        if v < 0 or v >= self.n:
            raise ValueError(f"User id {v} out of range [0, {self.n - 1}]")

    def validate_vertex(self, vertex: int) -> None:
        self._validate(vertex)

    def add_edge(self, u: int, v: int) -> None:
        self._validate(u)
        self._validate(v)
        self.adj[u].append(v)
        if u != v:
            self.adj[v].append(u)

    def get_connected_components_bfs(self) -> List[Set[int]]:
        visited = [False] * self.n
        comps: List[Set[int]] = []
        self.vertices_visited = 0
        self.edges_examined = 0
        for start in range(self.n):
            if visited[start]:
                continue
            comp: Set[int] = set()
            dq = deque([start])
            visited[start] = True
            while dq:
                u = dq.popleft()
                comp.add(u)
                self.vertices_visited += 1
                for w in self.adj[u]:
                    self.edges_examined += 1
                    if not visited[w]:
                        visited[w] = True
                        dq.append(w)
            comps.append(comp)
        return comps

    def get_connected_components_dfs(self) -> List[Set[int]]:
        visited = [False] * self.n
        comps: List[Set[int]] = []
        self.vertices_visited = 0
        self.edges_examined = 0
        for start in range(self.n):
            if visited[start]:
                continue
            comp: Set[int] = set()
            stack = [start]
            visited[start] = True
            while stack:
                u = stack.pop()
                comp.add(u)
                self.vertices_visited += 1
                for w in self.adj[u]:
                    self.edges_examined += 1
                    if not visited[w]:
                        visited[w] = True
                        stack.append(w)
            comps.append(comp)
        return comps

    def get_component_count(self) -> int:
        return len(self.get_connected_components_bfs())
