import sys

from aocd import submit

sys.setrecursionlimit(10_000_000)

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

## x
# inp = """F-7#F7
# L7|FJ|
# FJLJFJ
# L7F7L7
# FJ|L7|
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


# for line in grid:
#     print("".join(line))


###

target_seen = sum(grid[r][c] != "#" for r in range(nrows) for c in range(ncols))


def is_closed(r, c) -> bool:
    seen = set()
    if grid[r][c] in "|LJ":
        prev = (r - 1, c)
    elif grid[r][c] in "-7":
        prev = (r, c - 1)
    elif grid[r][c] == "F":
        prev = (r + 1, c)
    else:
        assert False

    while (r, c) not in seen:
        # print(f"{r=} {c=} {grid[r][c]=} {prev=}")
        seen.add((r, c))
        cur = (r, c)
        match grid[r][c]:
            case "|":
                assert prev in [(r - 1, c), (r + 1, c)]
                if prev[0] == r - 1:
                    r += 1
                else:
                    r -= 1
            case "-":
                assert prev in [(r, c - 1), (r, c + 1)]
                if prev[1] == c - 1:
                    c += 1
                else:
                    c -= 1
            case "F":
                assert prev in [(r, c + 1), (r + 1, c)]
                if prev[0] == r + 1:
                    c += 1
                else:
                    r += 1
            case "7":
                assert prev in [(r, c - 1), (r + 1, c)]
                if prev[0] == r + 1:
                    c -= 1
                else:
                    r += 1
            case "L":
                assert prev in [(r - 1, c), (r, c + 1)]
                if prev[0] == r - 1:
                    c += 1
                else:
                    r -= 1
            case "J":
                assert prev in [(r - 1, c), (r, c - 1)]
                if prev[0] == r - 1:
                    c -= 1
                else:
                    r -= 1
            case ".":
                # assert False, "Grid not complete"
                return False
            case "#":
                assert False, "path to obstruction in is_closed"
        prev = cur

    # Note: != intentional
    return len(seen) != target_seen

    return True


def is_valid():
    print("Testing")
    seen = set()
    r, c = next((r, c) for r in range(nrows) for c in range(ncols) if grid[r][c] == "-")
    prev = (r, c - 1)
    while (r, c) not in seen:
        # print(f"{r=} {c=} {grid[r][c]=} {prev=}")
        seen.add((r, c))
        cur = (r, c)
        match grid[r][c]:
            case "|":
                assert prev in [(r - 1, c), (r + 1, c)]
                if prev[0] == r - 1:
                    r += 1
                else:
                    r -= 1
            case "-":
                assert prev in [(r, c - 1), (r, c + 1)]
                if prev[1] == c - 1:
                    c += 1
                else:
                    c -= 1
            case "F":
                assert prev in [(r, c + 1), (r + 1, c)]
                if prev[0] == r + 1:
                    c += 1
                else:
                    r += 1
            case "7":
                assert prev in [(r, c - 1), (r + 1, c)]
                if prev[0] == r + 1:
                    c -= 1
                else:
                    r += 1
            case "L":
                assert prev in [(r - 1, c), (r, c + 1)]
                if prev[0] == r - 1:
                    c += 1
                else:
                    r -= 1
            case "J":
                assert prev in [(r - 1, c), (r, c - 1)]
                if prev[0] == r - 1:
                    c -= 1
                else:
                    r -= 1
            case ".":
                assert False, "Grid not complete"
            case "#":
                return False
        prev = cur

    return len(seen) == target_seen


positions = [(r, c) for r in range(nrows) for c in range(ncols) if grid[r][c] == "."]


def backtrack(i: int) -> bool:
    if i == len(positions):
        return is_valid()
    r, c = positions[i]

    # for c in "|-F7LJ"

    candidates = []

    n, e, s, w = get_nei(r, c)

    op = "|"
    A, B = n, s
    a, b = e, w
    if bool(a) == bool(b) == 0 and A is not False and B is not False:
        candidates.append(op)

    op = "-"
    A, B = e, w
    a, b = n, s
    if bool(a) == bool(b) == 0 and A is not False and B is not False:
        candidates.append(op)

    op = "F"
    A, B = e, s
    a, b = n, w
    if bool(a) == bool(b) == 0 and A is not False and B is not False:
        candidates.append(op)

    op = "7"
    A, B = s, w
    a, b = n, e
    if bool(a) == bool(b) == 0 and A is not False and B is not False:
        candidates.append(op)

    op = "L"
    A, B = n, e
    a, b = s, w
    if bool(a) == bool(b) == 0 and A is not False and B is not False:
        candidates.append(op)

    op = "J"
    A, B = n, w
    a, b = e, s
    if bool(a) == bool(b) == 0 and A is not False and B is not False:
        candidates.append(op)

    for candidate in candidates:
        grid[r][c] = candidate

        if is_closed(r, c):
            continue

        if backtrack(i + 1):
            return True

    grid[r][c] = "."

    return False


backtrack(0)

assert is_valid()

###

answer2 = 0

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
        assert grid[r][c] != "."
        if grid[r][c] in ".#":
            continue
        position_factor = 1 + r + 1000 * c
        # print(f"{r=} {c=} {position_factor=} {grid[r][c]=}")
        answer2 += position_factor * print_time[grid[r][c]]
print(answer2)
_ = submit
# submit(answer2, part="b", day=9, year=2026)
