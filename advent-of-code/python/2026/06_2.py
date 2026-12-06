import collections

from aocd import get_data, submit

inp = get_data(day=6, year=2026)
TARGET = 2026
INIT = {
    1: (47, 30),  # id -> r, c
    2: (29, 59),
    3: (56, 35),
}

m = collections.defaultdict(list)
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


def get_dists(start: int, ends: list[int]) -> dict[int, int]:
    q = collections.deque([start])
    seen = set(q)
    d = 0
    dist_to = {}
    while len(dist_to) != len(ends):
        for _ in range(len(q)):
            node = q.popleft()

            if node in ends:
                dist_to[node] = d

            for node2 in m[node]:
                if node2 in seen:
                    continue
                seen.add(node2)
                q.append(node2)

        d += 1

    return dist_to


min_r = min(r for r, _ in INIT.values()) - n
max_r = max(r for r, _ in INIT.values()) + n
min_c = min(c for _, c in INIT.values()) - n
max_c = max(c for _, c in INIT.values()) + n

target_dists = get_dists(TARGET, list(INIT))

# Determine possible positions for the target such that they
# are the expected distance from nodes 1, 2, and 3.
candidates = []
for r in range(min_r, max_r + 1):
    for c in range(min_c, max_c + 1):
        if all(
            abs(r1 - r) + abs(c1 - c) == target_dists[node]
            for node, (r1, c1) in INIT.items()
        ):
            candidates.append((r, c))

# Figure out the position and node for the top left
final_candidates = set()
for tl in corners:
    corner_dist = get_dists(tl, list(INIT) + [TARGET])

    for tl_r in range(min_r, max_r + 1):
        for tl_c in range(min_c, max_c + 1):
            for candidate in candidates:
                goals = INIT.copy()
                goals[TARGET] = candidate
                if all(
                    (r1 - tl_r) + (c1 - tl_c) == corner_dist[node]
                    for node, (r1, c1) in goals.items()
                ):
                    final_candidates.add(candidate)

assert len(final_candidates) == 1
target_r, target_c = list(final_candidates)[0]
answer2 = f"{target_r},{target_c}"
submit(answer2, part="b", day=6, year=2026)
