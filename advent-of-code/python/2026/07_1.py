import functools
import re

from aocd import get_data, submit

inp = get_data(day=7, year=2026)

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
        # This overwrites, but does not cause issues for part 1
        betweens[node] = (node1, node2)
    elif " is " in line:
        node, *_, node2 = line.split()
        dx, dy = map(int, re.findall(r"[-+]\d+", line))
        # This overwrites, but does not cause issues for part 1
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
        return (x2 + dx, y2 + dy)

    assert node in betweens

    node1, node2 = betweens[node]
    x1, y1 = resolve(node1)
    x2, y2 = resolve(node2)

    return ((x1 + x2) // 2, (y1 + y2) // 2)


shovel = resolve("SHOVEL")
answer1 = f"{shovel[0]},{shovel[1]}"
print(answer1)
submit(answer1, part="a", day=7, year=2026)
