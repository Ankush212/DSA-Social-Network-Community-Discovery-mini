"""Graph visualization using matplotlib."""
from __future__ import annotations

import os
from typing import List, Tuple

import matplotlib.pyplot as plt

# We avoid networkx entirely; use manual circular layout.


def _layout(n: int):
    import math
    pos = {}
    for i in range(n):
        angle = 2 * math.pi * i / max(n, 1)
        pos[i] = (math.cos(angle), math.sin(angle))
    return pos


def draw_components(users: int, friendships: List[Tuple[int, int]], components, title: str, out_path: str) -> None:
    pos = _layout(users)
    # map vertex -> component index
    comp_of = {}
    for idx, comp in enumerate(components):
        for v in comp:
            comp_of[v] = idx
    colors = plt.cm.tab10.colors
    node_colors = [colors[comp_of[v] % len(colors)] for v in range(users)]

    fig, ax = plt.subplots(figsize=(8, 6))
    # edges
    for u, v in friendships:
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        ax.plot([x1, x2], [y1, y2], "k-", alpha=0.5, linewidth=1)
    # nodes
    for v in range(users):
        x, y = pos[v]
        ax.scatter([x], [y], s=400, c=[node_colors[v]], zorder=3)
        ax.text(x, y, str(v), ha="center", va="center", fontsize=9, fontweight="bold", zorder=4)
    ax.set_title(title)
    ax.axis("off")
    fig.tight_layout()
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    fig.savefig(out_path, dpi=150)
    plt.close(fig)
