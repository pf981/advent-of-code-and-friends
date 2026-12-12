import functools
import collections
import heapq

from aocd import get_data, submit

inp = get_data(day=12, year=2026)
# inp = """Room "T":

# 92tt9
# 2929t
# TTt2T
# ttt29
# 99t9t

# ##.##
# ##..#
# ..#..
# #...#
# ##.##


# Room "t":

# t9tt9
# 9t2tt
# t9t9t
# tt22t
# 9tt29

# ##.##
# ##..#
# ..#..
# #..##
# ##.##


# Room "9":

# 92229
# ttt9t
# t2ttt
# t9t29
# 9tt9t

# ##.##
# ###.#
# ..#..
# #.###
# ##.##


# Room "2":

# 92299
# 222t2
# 222t2
# 9t222
# 29229

# ##.##
# #..##
# ..#..
# ##..#
# ##.##"""

rooms = {}  # room_name -> (recursive_grid, mundane_grid)
parts = inp.split("\n\n")
for i in range(0, len(parts), 3):
    room_name = parts[i].split('"')[1]
    print(room_name)

    recursive_grid = parts[i + 1].splitlines()
    mundane_grid = parts[i + 2].splitlines()

    rooms[room_name] = (recursive_grid, mundane_grid)

# Need to do path compression
# But you could start at any left point - that is 9MM+ points already.

# Actually, rooms only have one entry/exit. Are they all solvable in all directions (NS, NE, EW etc?). Do they all enter/exit the same place?

# No, they all have 4 holes, but the don't allow all paths. Maybe there is exactly one path possible?

# I think they all have one pair of valid edges


# I suppose you have r, c, depth
# bfs/dijkstra with path compression as you go

# ASSUME each cell (at a depth) has two valid edges and a cost a. NO

# Last year this was a straight up trick question - so same this year?
# Maybe it is a straight line from left to right? NO
# Maybe many rooms just are fully blocked? NO
# Maybe they all have the same cost? NO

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

# Oh, I think you could have just said the cost to go from anywhere to anywhere at depth 8 is 0. Then always add 1 to cost


# FIXME: You might be off by one. This might get you to the inner edge of the
#        cell, and you need 1 to hop onto the next cell
@functools.cache
def get_cost(from_: str, to_: str, room: str, depth: int) -> int | None:
    assert from_ != to_
    print(f"{from_=} {to_=} {room=} {depth=}")
    # if depth == 8:  # FIXME: Should this be 9?
    if depth == 9:  # FIXME: Should this be 9?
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
                    return d + 1  # FIXME:
                    # return d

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
        if (r, c) == target:  # FIXME: Do I need dir in target?
            cost = get_cost(from_=entry_dir, to_=to_, room=g[r][c], depth=depth + 1)
            if cost is not None:
                print(f"Found {d=}: {from_=} {to_=} {room=} {depth=}")
                return d + cost  # FIXME: Think I need this to go to next cell
            # return d + 1  # FIXME: Think I need this to go to next cell
            # return d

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


for room in rooms:
    print(f"{room=}")
    for a in "NESW":
        for b in "NESW":
            if a == b:
                continue
            cost = get_cost(a, b, room, 8)
            print(f" {a}->{b} {cost=}")
    print()

# One recursion
for room in rooms:
    print(f"{room=}")
    for a in "NESW":
        for b in "NESW":
            if a == b:
                continue
            cost = get_cost(a, b, room, 7)
            print(f" {a}->{b} {cost=}")
    print()

# answer1 = get_cost(from_="W", to_="E", room="T", depth=1)
answer1 = (
    get_cost(from_="W", to_="E", room="T", depth=0) - 1
)  # FIXME: Think -1 as we don't transition out
print(answer1)
_ = submit
submit(answer1, part="a", day=12, year=2026)


# import collections

# g = rooms["T"][0]
# collections.Counter(g[r][0] for r in range(nrows))
# # I'm guessing that onl

# # I'm guessing that this is the entrypoint - the middle
# # So let's ASSUME that everything only has entries/exits in the middle of the row/column
# [g[r][0] for r in range(nrows)][nrows // 2]
