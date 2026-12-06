import collections

import networkx as nx
from aocd import get_data
from pyvis.network import Network

inp = get_data(day=6, year=2026)
TARGET = 2026
INIT = [
    (1, 47, 30),
    (2, 29, 59),
    (3, 56, 35),
]

# inp = """7-8
# 6-9,8
# 1-4,6
# 5-7,6,2
# 9-2,4
# 3-1
# 8-3"""
# TARGET = 7
# INIT = [
#     (1, 11, 20),  # id, r, c
#     (2, 10, 22),
#     (3, 12, 20),
# ]
# 2 and 3 are corners. That is not the case for real input
# How do you infer what position the top left corner should be?


m = collections.defaultdict(list)
# Corners: 2 connections.  x4
# Edges: 3 connections. x(n - 2) * 4
for line in inp.splitlines():
    a, bb = line.split("-")
    a = int(a)
    for b in bb.split(","):
        b = int(b)
        m[a].append(b)
        m[b].append(a)

corners = [node for node in m if len(m[node]) == 2]
edges = [node for node in m if len(m[node]) == 3]
n = len(edges) // 4 + 2


G = nx.Graph()
edges = []
for a in m:
    for b in m[a]:
        if a > b:
            continue

        a1 = a
        if a in (1, 2, 3):
            a1 = f"XXX {a} {INIT[a - 1][1:]} XXX"
        if b in (1, 2, 3):
            b = f"XXX {b} {INIT[b - 1][1:]} XXX"
        edges.append((str(a1), str(b), 1))
G.add_weighted_edges_from(edges)
for node in G.nodes():
    col = "skyblue"
    if node == str(TARGET):
        col = "red"
    if "XXX" in node:
        col = "orange"
    G.nodes[node]["color"] = col

net = Network(height="500px", width="100%", notebook=False, cdn_resources="remote")
net.from_nx(G)
net.show_buttons(filter_=["physics"])

net.write_html("network.html")
