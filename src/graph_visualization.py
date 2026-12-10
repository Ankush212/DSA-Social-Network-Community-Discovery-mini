"""Dynamic, scalable graph visualization using matplotlib (no NetworkX).

The visualization is fully data-driven: it auto-detects the number of users,
friendship edges, connected components, and community colors from the input
data. Nothing is hardcoded.
"""
from __future__ import annotations

import math
import os
from typing import Dict, List, Set, Tuple

import matplotlib.pyplot as plt


def _spring_layout_component(nodes: List[int], adj: Dict[int, List[int]],
                             iterations: int = 100, scale: float = 1.0) -> Dict[int, Tuple[float, float]]:
    """Force-directed (Fruchterman-Reingold style) layout for one component.

    Keeps connected users close while spreading nodes apart to reduce overlap.
    """
    k = len(nodes)
    if k == 0:
        return {}
    if k == 1:
        return {nodes[0]: (0.0, 0.0)}

    index = {v: i for i, v in enumerate(nodes)}
    pos = {v: (math.cos(2 * math.pi * i / k) * 0.5,
               math.sin(2 * math.pi * i / k) * 0.5) for i, v in enumerate(nodes)}

    # repulsion strength and area
    area = scale * scale
    repulsion = area / max(k, 1)

    for _ in range(iterations):
        disp: Dict[int, List[float]] = {v: [0.0, 0.0] for v in nodes}

        # repulsive forces between all pairs
        for i in range(k):
            vi = nodes[i]
            xi, yi = pos[vi]
            for j in range(i + 1, k):
                vj = nodes[j]
                xj, yj = pos[vj]
                dx = xi - xj
                dy = yi - yj
                dist2 = dx * dx + dy * dy
                if dist2 == 0:
                    dx, dy = 0.01, 0.01
                    dist2 = dx * dx + dy * dy
                dist = math.sqrt(dist2)
                force = repulsion / dist
                disp[vi][0] += dx / dist * force
                disp[vi][1] += dy / dist * force
                disp[vj][0] -= dx / dist * force
                disp[vj][1] -= dy / dist * force

        # attractive forces along edges (unique edges only)
        seen_edges: Set[Tuple[int, int]] = set()
        for u, nbrs in adj.items():
            if u not in index:
                continue
            for v in nbrs:
                if v not in index or u == v:
                    continue
                edge = (u, v) if u < v else (v, u)
                if edge in seen_edges:
                    continue
                seen_edges.add(edge)
                xu, yu = pos[u]
                xv, yv = pos[v]
                dx = xu - xv
                dy = yu - yv
                dist2 = dx * dx + dy * dy
                dist = math.sqrt(dist2)
                if dist == 0:
                    continue
                force = dist * dist / repulsion
                disp[u][0] -= dx / dist * force
                disp[u][1] -= dy / dist * force
                disp[v][0] += dx / dist * force
                disp[v][1] += dy / dist * force

        # apply displacement with cooling
        temp = scale * 0.1 * (1 - _ / iterations)
        for v in nodes:
            dx, dy = disp[v]
            dist = math.hypot(dx, dy)
            if dist > 0:
                move = min(dist, temp)
                pos[v] = (pos[v][0] + dx / dist * move,
                          pos[v][1] + dy / dist * move)

    return pos


def _clustered_layout(users: int, friendships: List[Tuple[int, int]], components) -> Dict[int, Tuple[float, float]]:
    """Arrange each connected component in its own cluster, separated on a ring.

    Within each component a spring layout keeps friends close but readable.
    Different components are separated so communities are easy to distinguish.
    """
    comp_list = [set(c) for c in components]
    comp_of: Dict[int, int] = {}
    for idx, comp in enumerate(comp_list):
        for v in comp:
            comp_of[v] = idx

    # build adjacency (deduplicated)
    adj: Dict[int, List[int]] = {v: [] for v in range(users)}
    seen_edges: Set[Tuple[int, int]] = set()
    for u, v in friendships:
        if u < 0 or u >= users or v < 0 or v >= users or u == v:
            continue
        edge = (u, v) if u < v else (v, u)
        if edge in seen_edges:
            continue
        seen_edges.add(edge)
        adj[u].append(v)
        adj[v].append(u)

    n_comps = max(len(comp_list), 1)
    ring_radius = max(4.0, 2.0 * math.sqrt(n_comps))
    cluster_radius = max(1.5, 1.0 * math.sqrt(max(len(c) for c in comp_list) if comp_list else 1))

    pos: Dict[int, Tuple[float, float]] = {}
    for idx, comp in enumerate(comp_list):
        members = sorted(comp)
        k = len(members)
        comp_angle = 2 * math.pi * idx / n_comps
        cx = ring_radius * math.cos(comp_angle)
        cy = ring_radius * math.sin(comp_angle)

        if k == 1:
            pos[members[0]] = (cx, cy)
        else:
            local = _spring_layout_component(members, adj, iterations=150, scale=cluster_radius)
            for v in members:
                lx, ly = local[v]
                pos[v] = (cx + lx, cy + ly)

    return pos


def draw_components(users: int, friendships: List[Tuple[int, int]], components, title: str,
                    out_path: str) -> None:
    """Draw a fully dynamic, data-driven social network community graph.

    Args:
        users: total number of users (vertex count).
        friendships: list of (u, v) undirected friendship edges.
        components: iterable of communities, each an iterable of user ids.
        title: chart title.
        out_path: output PNG path.
    """
    if users < 0:
        raise ValueError("Number of users must be non-negative")

    comp_list = [set(c) for c in components]
    # ensure every user appears in exactly one component
    all_users = set(range(users))
    covered = set().union(*comp_list) if comp_list else set()
    missing = all_users - covered
    for v in sorted(missing):
        comp_list.append({v})

    pos = _clustered_layout(users, friendships, comp_list)

    comp_of: Dict[int, int] = {}
    for idx, comp in enumerate(comp_list):
        for v in comp:
            comp_of[v] = idx

    n_communities = len(comp_list)
    n_edges = len({(min(u, v), max(u, v)) for u, v in friendships
                   if 0 <= u < users and 0 <= v < users and u != v})

    colors = plt.cm.tab10.colors
    node_colors = [colors[comp_of[v] % len(colors)] for v in range(users)]

    fig = plt.figure(figsize=(max(9, 0.08 * users), max(7, 0.06 * users)))
    ax = fig.add_subplot(111)

    # edges (deduplicated)
    drawn_edges: Set[Tuple[int, int]] = set()
    for u, v in friendships:
        if u < 0 or u >= users or v < 0 or v >= users or u == v:
            continue
        edge = (u, v) if u < v else (v, u)
        if edge in drawn_edges:
            continue
        drawn_edges.add(edge)
        if u not in pos or v not in pos:
            continue
        x1, y1 = pos[u]
        x2, y2 = pos[v]
        ax.plot([x1, x2], [y1, y2], "k-", alpha=0.5, linewidth=1.2, zorder=1)

    # nodes
    for v in range(users):
        x, y = pos[v]
        ax.scatter([x], [y], s=450, c=[node_colors[v]], edgecolors="black",
                   linewidth=0.9, zorder=3)
        ax.text(x, y, str(v), ha="center", va="center", fontsize=9,
                fontweight="bold", color="white", zorder=4)

    ax.set_title(title, fontsize=15, fontweight="bold", pad=15)
    ax.axis("off")
    ax.set_aspect("equal")

    # statistics text
    stats = (f"Users: {users}   Friendships: {n_edges}   "
             f"Communities: {n_communities}")
    fig.text(0.5, 0.02, stats, ha="center", fontsize=11, style="italic")

    # legend: community id -> member list
    legend_elements = []
    for idx, comp in enumerate(comp_list):
        members = sorted(comp)
        label = f"Community {idx}: " + ", ".join(str(m) for m in members)
        color = colors[idx % len(colors)]
        from matplotlib.lines import Line2D
        legend_elements.append(Line2D([0], [0], marker="o", color="w",
                                      markerfacecolor=color, markeredgecolor="black",
                                      markersize=10, label=label))
    if legend_elements:
        ax.legend(handles=legend_elements, loc="center left",
                  bbox_to_anchor=(1.02, 0.5), fontsize=9, title="Communities",
                  title_fontsize=10, frameon=True)

    fig.tight_layout(rect=[0, 0.03, 0.78, 1])
    os.makedirs(os.path.dirname(out_path), exist_ok=True) if os.path.dirname(out_path) else None
    fig.savefig(out_path, dpi=150, bbox_inches="tight")
    plt.close(fig)
