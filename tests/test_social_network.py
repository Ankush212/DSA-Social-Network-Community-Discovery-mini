import random
import pytest
from src.dsu import DSU
from src.graph_bfs import Graph


def norm(communities):
    return sorted(sorted(c) for c in communities)


def test_zero_users():
    dsu = DSU(0)
    assert dsu.get_communities() == []
    assert dsu.get_component_count() == 0
    g = Graph(0)
    assert g.get_connected_components_bfs() == []
    assert g.get_connected_components_dfs() == []


def test_one_user():
    dsu = DSU(1)
    assert dsu.get_communities() == [{0}]
    assert dsu.get_component_count() == 1


def test_no_friendships():
    dsu = DSU(4)
    assert dsu.get_component_count() == 4


def test_all_connected():
    dsu = DSU(5)
    for i in range(4):
        dsu.add_friendship(i, i + 1)
    assert dsu.get_component_count() == 1


def test_multiple_communities():
    dsu = DSU(8)
    for u, v in [(0, 1), (1, 2), (3, 4), (5, 6)]:
        dsu.add_friendship(u, v)
    assert dsu.get_component_count() == 4


def test_duplicate_friendship():
    dsu = DSU(3)
    dsu.add_friendship(0, 1)
    before = dsu.get_component_count()
    merged = dsu.add_friendship(0, 1)
    assert merged is False
    assert dsu.get_component_count() == before


def test_self_link():
    dsu = DSU(3)
    before = dsu.get_component_count()
    merged = dsu.add_friendship(1, 1)
    assert merged is False
    assert dsu.get_component_count() == before


def test_invalid_negative():
    dsu = DSU(3)
    with pytest.raises(ValueError):
        dsu.add_friendship(-1, 0)


def test_invalid_high():
    dsu = DSU(3)
    with pytest.raises(ValueError):
        dsu.add_friendship(0, 5)


def test_repeated_union():
    dsu = DSU(4)
    dsu.add_friendship(0, 1)
    dsu.add_friendship(2, 3)
    merged = dsu.add_friendship(0, 2)
    assert merged is True
    assert dsu.get_component_count() == 1


def test_same_component_friendship():
    dsu = DSU(4)
    dsu.add_friendship(0, 1)
    dsu.add_friendship(1, 2)
    before = dsu.get_component_count()
    merged = dsu.add_friendship(0, 2)
    assert merged is False
    assert dsu.get_component_count() == before


def test_add_between_isolated():
    dsu = DSU(2)
    merged = dsu.add_friendship(0, 1)
    assert merged is True
    assert dsu.get_component_count() == 1


def test_merge_two_communities():
    dsu = DSU(6)
    for u, v in [(0, 1), (2, 3)]:
        dsu.add_friendship(u, v)
    before = dsu.get_component_count()
    dsu.add_friendship(1, 2)
    assert dsu.get_component_count() == before - 1


def test_incremental_duplicate_after_merge():
    dsu = DSU(4)
    dsu.add_friendship(0, 1)
    dsu.add_friendship(2, 3)
    dsu.add_friendship(0, 2)
    before = dsu.get_component_count()
    merged = dsu.add_friendship(0, 3)
    assert merged is False
    assert dsu.get_component_count() == before


def test_dsu_vs_bfs():
    n = 10
    edges = [(0, 1), (1, 2), (3, 4), (5, 6), (6, 7)]
    dsu = DSU(n)
    g = Graph(n)
    for u, v in edges:
        dsu.add_friendship(u, v)
        g.add_edge(u, v)
    assert norm(dsu.get_communities()) == norm(g.get_connected_components_bfs())


def test_dsu_vs_dfs():
    n = 10
    edges = [(0, 1), (1, 2), (3, 4), (5, 6), (6, 7)]
    dsu = DSU(n)
    g = Graph(n)
    for u, v in edges:
        dsu.add_friendship(u, v)
        g.add_edge(u, v)
    assert norm(dsu.get_communities()) == norm(g.get_connected_components_dfs())


def test_graph_duplicate_self():
    g = Graph(4)
    g.add_edge(0, 0)
    g.add_edge(0, 1)
    g.add_edge(0, 1)
    comps = g.get_connected_components_bfs()
    assert any({0, 1} <= c for c in comps)


def test_scenario():
    users = 10
    g = Graph(users)
    dsu = DSU(users)
    for u, v in [(0, 1), (1, 2), (3, 4), (5, 6), (6, 7)]:
        g.add_edge(u, v); dsu.add_friendship(u, v)
    assert dsu.get_component_count() == 5
    dsu.add_friendship(2, 3); g.add_edge(2, 3)
    assert dsu.get_component_count() == 4
    assert not dsu.add_friendship(4, 0)
    assert dsu.get_component_count() == 4
    dsu.add_friendship(8, 9); g.add_edge(8, 9)
    assert dsu.get_component_count() == 3


def test_oracle():
    rng = random.Random(42)
    for _ in range(50):
        n = rng.randint(1, 30)
        m = rng.randint(0, 60)
        edges = []
        for _ in range(m):
            u = rng.randrange(n)
            v = rng.randrange(n)
            edges.append((u, v))
        dsu = DSU(n)
        for u, v in edges:
            dsu.add_friendship(u, v)
        # independent oracle BFS
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            if u != v:
                adj[v].append(u)
        seen = [False] * n
        comps = []
        for s in range(n):
            if seen[s]:
                continue
            stack = [s]
            seen[s] = True
            comp = set()
            while stack:
                x = stack.pop()
                comp.add(x)
                for y in adj[x]:
                    if not seen[y]:
                        seen[y] = True
                        stack.append(y)
            comps.append(comp)
        assert norm(dsu.get_communities()) == norm(comps)


def test_large_merge():
    n = 100
    dsu = DSU(n)
    for i in range(0, 49):
        dsu.add_friendship(i, i + 1)
    for i in range(50, 99):
        dsu.add_friendship(i, i + 1)
    before = dsu.get_component_count()
    merged = dsu.add_friendship(0, 50)
    assert merged is True
    assert dsu.get_component_count() == before - 1


def test_main_interactive_input(monkeypatch, capsys):
    inputs = iter(['10','0 1','1 2','3 4','5 6','','1','7'])
    monkeypatch.setattr('builtins.input', lambda prompt='': next(inputs))
    from src.main import main
    main()
    out = capsys.readouterr().out
    assert '{0, 1, 2}' in out
    assert 'count:' in out or 'count' in out

