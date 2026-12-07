import re

import z3
from aocd import get_data, submit

inp = get_data(day=7, year=2026)
# inp = """A is at 10606,13707
# B is +17,-161 from A
# C is -91,+60 from D
# E is at 10379,13888
# G is +0,-0 from H
# SHOVEL is between F and C
# F is at 9960,13817
# D is between E and B"""

positions = {}  # node -> (x, y)
deltas = []  # (node, node2, dx, dy)
betweens = []  # (node, node1, node2)

all_nodes = set()


o = z3.Solver()


for line in inp.splitlines():
    if "is at" in line:
        node = line.split()[0]
        x, y = map(int, re.findall(r"-?\d+", line))
        assert node not in positions
        positions[node] = (x, y)

        all_nodes.add(node)
    elif " is between " in line:
        node, _, _, node1, _, node2 = line.split()
        betweens.append((node, node1, node2))

        all_nodes.add(node)
        all_nodes.add(node1)
        all_nodes.add(node2)
    elif " is " in line:
        node, *_, node2 = line.split()
        dx, dy = map(int, re.findall(r"[-+]\d+", line))
        deltas.append((node, node2, dx, dy))

        all_nodes.add(node)
        all_nodes.add(node2)
    else:
        assert False

z3_nodes = {}  # node -> [z3_x, z3_y]
for node in all_nodes:
    z3_nodes[node] = [z3.Real(f"{node}_x"), z3.Real(f"{node}_y")]
    # z3_nodes[node] = [z3.Int(f"{node}_x"), z3.Int(f"{node}_y")]

    # TEST
    o.add(z3_nodes[node][0] >= 0)
    o.add(z3_nodes[node][1] >= 0)
    o.add(z3_nodes[node][0] <= 50_000)
    o.add(z3_nodes[node][1] <= 50_000)

# positions = {}  # node -> (x, y)
# deltas = []  # (node, node2, dx, dy)
# betweens = []  # (node, node1, node2)

for node, (x, y) in positions.items():
    o.add(z3_nodes[node][0] == x)
    o.add(z3_nodes[node][1] == y)

for node, node2, dx, dy in deltas:
    o.add(z3_nodes[node][0] == z3_nodes[node2][0] + dx)
    o.add(z3_nodes[node][1] == z3_nodes[node2][1] + dy)

for node, node1, node2 in betweens:
    o.add(z3_nodes[node][0] == (z3_nodes[node1][0] + z3_nodes[node2][0]) / 2)
    o.add(z3_nodes[node][1] == (z3_nodes[node1][1] + z3_nodes[node2][1]) / 2)

    # o.add(2 * z3_nodes[node][0] - z3_nodes[node1][0] == z3_nodes[node2][0])
    # o.add(2 * z3_nodes[node][1] - z3_nodes[node1][1] == z3_nodes[node2][1])

    # FIXME: WHY DOESN"T THIS WORK!?
    # x = (x1 + x2) // 2
    # => 2 * x = x1 + x2
    # => x2 = 2 * x - x1
    # o.add(2 * z3_nodes[node][0] - z3_nodes[node1][0] == z3_nodes[node2][0])
    # o.add(2 * z3_nodes[node][1] - z3_nodes[node1][1] == z3_nodes[node2][1])

print(o.check())
_ = submit
answer = f"{o.model()[z3_nodes['X'][0]]},{o.model()[z3_nodes['X'][1]]}"
print(answer)
# Maybe "14352,13787"
submit(answer, part="b", day=7, year=2026)
