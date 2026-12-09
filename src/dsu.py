"""Disjoint Set Union (DSU) with path compression and union by size."""
from __future__ import annotations

from typing import Dict, List, Set


class DSU:
    """Disjoint Set Union supporting incremental friendship additions."""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("Number of users must be non-negative")
        self.n = n
        self.parent = list(range(n))
        self.size = [1] * n
        self._component_count = n
        # operation counters for benchmarking
        self.find_calls = 0
        self.union_attempts = 0
        self.successful_unions = 0
        self.redundant_unions = 0

    def _validate(self, x: int) -> None:
        if not isinstance(x, int) or isinstance(x, bool):
            raise ValueError("User id must be an integer")
        if x < 0 or x >= self.n:
            raise ValueError(f"User id {x} out of range [0, {self.n - 1}]")

    def find(self, x: int) -> int:
        self._validate(x)
        self.find_calls += 1
        root = x
        # iterative path compression
        while self.parent[root] != root:
            root = self.parent[root]
        # compress
        while self.parent[x] != root:
            nxt = self.parent[x]
            self.parent[x] = root
            x = nxt
        return root

    def union(self, a: int, b: int) -> bool:
        self._validate(a)
        self._validate(b)
        self.union_attempts += 1
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            self.redundant_unions += 1
            return False
        # union by size
        if self.size[ra] < self.size[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        self.size[ra] += self.size[rb]
        self._component_count -= 1
        self.successful_unions += 1
        return True

    def connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)

    def add_friendship(self, u: int, v: int) -> bool:
        return self.union(u, v)

    def get_component_count(self) -> int:
        return self._component_count

    def get_component_size(self, x: int) -> int:
        return self.size[self.find(x)]

    def get_communities(self) -> List[Set[int]]:
        groups: Dict[int, List[int]] = {}
        for i in range(self.n):
            r = self.find(i)
            groups.setdefault(r, []).append(i)
        return [set(v) for v in groups.values()]

    def reset_counters(self) -> None:
        self.find_calls = 0
        self.union_attempts = 0
        self.successful_unions = 0
        self.redundant_unions = 0
