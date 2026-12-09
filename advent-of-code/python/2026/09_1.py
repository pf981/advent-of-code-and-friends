from aocd import submit

# inp = get_data(day=9, year=2026)
with open("2026_19.txt") as f:
    inp = f.read()
# inp = """...#..
# ......
# F...F.
# L..7..
# ......
# ...#.."""
# inp = """..........
# .|.F..|...
# ..|....-..
# ...L.F-..J
# L...#...-.
# .....-...|
# ..7#L..|..
# |.........
# ..||..-.-.
# .........."""

## Completed eg
# inp = """F-7#F7
# L.....
# F..JF.
# L..7..
# F.....
# L-J#LJ"""


def get_nei(
    r: int, c: int
) -> tuple[bool | None, bool | None, bool | None, bool | None]:
    n, e, s, w = None, None, None, None

    # n
    if r == 0 or grid[r - 1][c] in "#-LJ":
        n = False
    elif grid[r - 1][c] in "|F7":
        n = True

    # e
    if c == ncols - 1 or grid[r][c + 1] in "#FL|":
        e = False
    elif grid[r][c + 1] in "-7J":
        e = True

    # s
    if r == nrows - 1 or grid[r + 1][c] in "#-F7":
        s = False
    elif grid[r + 1][c] in "|LJ":
        s = True

    # w
    if c == 0 or grid[r][c - 1] in "#|7J":
        w = False
    elif grid[r][c - 1] in "-FL":
        w = True

    return n, e, s, w


def get_char(neis):
    n, e, s, w = neis

    # |
    # if (n, e) == (True, True):
    #     return "|"
    # if (n, e) in [(True, None), (None, True)]:
    #     if (s, w) == (False, False):
    #         return "|"
    A, B = n, s
    a, b = e, w
    if (A, B) == (True, True):
        return "|"
    if (a, b) == (False, False):
        return "|"

    # -
    A, B = e, w
    a, b = n, s
    if (A, B) == (True, True):
        return "-"
    if (a, b) == (False, False):
        return "-"

    # F
    A, B = e, s
    a, b = n, w
    if (A, B) == (True, True):
        return "F"
    if (a, b) == (False, False):
        return "F"

    # 7
    A, B = s, w
    a, b = n, e
    if (A, B) == (True, True):
        return "7"
    if (a, b) == (False, False):
        return "7"

    # L
    A, B = n, e
    a, b = s, w
    if (A, B) == (True, True):
        return "L"
    if (a, b) == (False, False):
        return "L"

    # J
    A, B = n, w
    a, b = e, s
    if (A, B) == (True, True):
        return "J"
    if (a, b) == (False, False):
        return "J"

    return "."


grid = [list(line) for line in inp.splitlines()]
nrows = len(grid)
ncols = len(grid[0])
# yes, no, maybe | True, False, None
# NESW

for _ in range(100):
    for r in range(nrows):
        for c in range(ncols):
            neis = get_nei(r, c)

            if grid[r][c] != ".":
                continue

            grid[r][c] = get_char(neis)


for line in grid:
    print("".join(line))

answer1 = 0

print_time = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

for r in range(nrows):
    for c in range(ncols):
        if grid[r][c] in ".#":
            continue
        position_factor = 1 + r + 1000 * c
        # print(f"{r=} {c=} {position_factor=} {grid[r][c]=}")
        answer1 += position_factor * print_time[grid[r][c]]
print(answer1)
_ = submit
# submit(answer1, part="a", day=9, year=2026)
