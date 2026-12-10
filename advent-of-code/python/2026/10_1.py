import collections

from aocd import get_data, submit

inp = get_data(day=10, year=2026)
# inp = """###################
# #@#...#@....#@....#
# #.#.#.#.###.#.#####
# #...#.#.#.#.#.#...#
# #.#####.#.#.#.#.#.#
# #....S#...#S#...#S#
# ###################

# #########################
# #@..#.#@....#@..#.#@....#
# #.###.#.#####.#.#.#####.#
# #.....#.#...#.#.#.#.#...#
# #####.#.#.###.###.#.#.###
# #....S#....S#....S#....S#
# #########################

# #########################
# #@..#...#@....#.#@......#
# #.#.#.#.#.#####.#.#.#####
# #.#...#.#.#.....#.#.....#
# #.#######.#.###.#.#####.#
# #...#...#.#...#.#.#...#.#
# #.#.#.###.###.#.#.###.#.#
# #.#....S#.....#S#...#..S#
# #########################"""


# I think they're all blocked from each other
answer1 = 1
for part in inp.split("\n\n"):
    lines = part.splitlines()
    nrows = len(lines)
    ncols = len(lines[0])

    robots = set()
    ends = set()
    valid_poss = set()

    for r in range(nrows):
        for c in range(ncols):
            match lines[r][c]:
                case "#":
                    pass
                case "@":
                    valid_poss.add((r, c))
                    robots.add((r, c))
                case "S":
                    valid_poss.add((r, c))
                    ends.add((r, c))
                case ".":
                    valid_poss.add((r, c))
                case _:
                    assert False

    d_sum = 0
    for robot in robots:
        q = collections.deque([robot])
        seen = {robot}
        d = 0
        while q:
            for _ in range(len(q)):
                r, c = q.popleft()

                if (r, c) in ends:
                    break

                for dr, dc in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                    r2 = r + dr
                    c2 = c + dc

                    if (r2, c2) not in valid_poss:
                        continue
                    if (r2, c2) in seen:
                        continue
                    seen.add((r2, c2))

                    q.append((r2, c2))

            else:
                d += 1
                continue
            break

        assert (r, c) in ends
        print(f"{d=}")
        d_sum += d
    answer1 *= d_sum

    print(f"{robots=} {ends=} {valid_poss=}")

print(answer1)
_ = submit
submit(answer1, part="a", day=10, year=2026)
