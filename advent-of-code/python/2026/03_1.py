from aocd import get_data, submit

inp = get_data(day=3, year=2026)

grid = inp.splitlines()

nrows = len(grid)
ncols = len(grid[0])
squares = {(r, c) for r in range(nrows) for c in range(ncols) if grid[r][c] == "#"}

answer1 = 0
for r in range(nrows):
    for c in range(ncols):
        if (r, c) not in squares:
            continue
        for d in range(1, nrows):
            if (
                (r, c + d) in squares
                and (r + d, c + d) in squares
                and (r + d, c) in squares
            ):
                answer1 += 1

submit(answer1, part="a", day=3, year=2026)
