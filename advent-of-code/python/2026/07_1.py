import functools
import re

from aocd import get_data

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
deltas = {}  # node -> (node2, dx, dy)
betweens = {}  # node -> (node1, node2)


for line in inp.splitlines():
    if "is at" in line:
        node = line.split()[0]
        x, y = map(int, re.findall(r"-?\d+", line))
        positions[node] = (x, y)
    elif " is between " in line:
        node, _, _, node1, _, node2 = line.split()
        # assert node not in betweens# FIXME
        betweens[node] = (node1, node2)
    elif " is " in line:
        node, *_, node2 = line.split()
        dx, dy = map(int, re.findall(r"[-+]\d+", line))
        # print(line)
        # assert node not in deltas # FIXME: THIS IS JUST A TEXT - WILL NOT HAVE ALL
        deltas[node] = (node2, dx, dy)
    else:
        assert False


@functools.cache
def resolve(node: str) -> tuple[int, int]:
    if node in positions:
        return positions[node]

    if node in deltas:
        node2, dx, dy = deltas[node]

        x2, y2 = resolve(node2)
        # return (x2 - dx, y2 - dy)  # FIXME: TEST
        return (x2 + dx, y2 + dy)

    assert node in betweens

    node1, node2 = betweens[node]
    x1, y1 = resolve(node1)
    x2, y2 = resolve(node2)

    return ((x1 + x2) // 2, (y1 + y2) // 2)


shovel = resolve("SHOVEL")
answer1 = ",".join(map(str, shovel))
print(answer1)
# _ = submit
submit(answer1, part="a", day=7, year=2026)

# resolve("F")
# resolve("C")
# resolve("D")
