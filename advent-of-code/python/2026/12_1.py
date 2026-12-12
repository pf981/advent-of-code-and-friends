import collections
import functools
import heapq

from aocd import get_data, submit

inp = get_data(day=12, year=2026)

rooms = {}  # room_name -> (recursive_grid, mundane_grid)
parts = inp.split("\n\n")
for i in range(0, len(parts), 3):
    room_name = parts[i].split('"')[1]
    recursive_grid = parts[i + 1].splitlines()
    mundane_grid = parts[i + 2].splitlines()

    rooms[room_name] = (recursive_grid, mundane_grid)

# bfs/dijkstra with path compression as you go
# Assume each cell (regardless of depth) only accepts entry at the middle point of each edge

nrows = len(rooms["T"][0])
ncols = len(rooms["T"][1])

assert nrows % 2
assert ncols % 2

dir_to_rc = {
    "N": (0, ncols // 2),
    "E": (nrows // 2, ncols - 1),
    "S": (nrows - 1, ncols // 2),
    "W": (nrows // 2, 0),
}

to_to_from = {
    "N": "S",
    "E": "W",
    "S": "N",
    "W": "E",
}


@functools.cache
def get_cost(from_: str, to_: str, room: str, depth: int) -> int | None:
    assert from_ != to_

    if depth == 9:
        q = collections.deque([dir_to_rc[from_]])
        g = rooms[room][1]
        assert g[dir_to_rc[from_][0]][dir_to_rc[from_][1]] == "."
        assert g[dir_to_rc[to_][0]][dir_to_rc[to_][1]] == "."
        target = dir_to_rc[to_]
        seen = set(q)
        d = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()
                if (r, c) == target:
                    return d + 1

                for dr, dc in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                    r2 = r + dr
                    c2 = c + dc

                    if not (0 <= r2 < nrows and 0 <= c2 < ncols):
                        continue
                    if g[r2][c2] != ".":
                        continue

                    if (r2, c2) in seen:
                        continue
                    seen.add((r2, c2))

                    q.append((r2, c2))

            d += 1

        return None

    # Recursive
    heap = [(0, from_, *dir_to_rc[from_])]
    g = rooms[room][0]

    target = dir_to_rc[to_]
    seen = set()
    while heap:
        d, entry_dir, r, c = heapq.heappop(heap)
        if (r, c) == target:
            cost = get_cost(from_=entry_dir, to_=to_, room=g[r][c], depth=depth + 1)
            if cost is not None:
                return d + cost

        if (entry_dir, r, c) in seen:
            continue
        seen.add((r, c))

        for dir, dr, dc in [("N", -1, 0), ("W", 0, -1), ("E", 0, 1), ("S", 1, 0)]:
            r2 = r + dr
            c2 = c + dc

            if not (0 <= r2 < nrows and 0 <= c2 < ncols):
                continue

            if entry_dir == dir:
                continue
            cost = get_cost(from_=entry_dir, to_=dir, room=g[r][c], depth=depth + 1)
            if cost is None:
                continue

            from2 = to_to_from[dir]

            heapq.heappush(heap, (d + cost, from2, r2, c2))

        d += 1

    return None


answer1 = get_cost(from_="W", to_="E", room="T", depth=0) - 1
submit(answer1, part="a", day=12, year=2026)
