import collections

from aocd import get_data, submit

inp = get_data(day=6, year=2026)

m = collections.defaultdict(list)
# Corners: 2 connections. 4
# Edges: 3 connections. (n - 2) * 4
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

q = collections.deque(corners)
seen = set(corners)
while len(q) > 1:
    for _ in range(len(q)):
        node = q.popleft()

        for node2 in m[node]:
            if node2 in seen:
                continue
            seen.add(node2)
            q.append(node2)

answer1 = q[0]
submit(answer1, part="a", day=6, year=2026)
