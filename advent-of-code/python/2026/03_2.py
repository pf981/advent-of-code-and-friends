from aocd import get_data, submit

inp = get_data(day=3, year=2026)

grid = inp.splitlines()

nrows = len(grid)
ncols = len(grid[0])
squares = {(r, c) for r in range(nrows) for c in range(ncols) if grid[r][c] == "#"}

seen = set()
for r in range(nrows):
    for c in range(ncols):
        if (r, c) not in squares:
            continue
        for d1 in range(max(nrows, ncols)):
            for d2 in range(max(nrows, ncols)):
                if d1 == d2 == 0:
                    continue

                # TR, BR, BL
                tr = (r + d1, c + d2)
                br = (r + d2, c - d1)
                bl = (tr[0] + d2, tr[1] - d1)
                sqs = [tr, br, bl]
                if all(sq in squares for sq in sqs):
                    seen.add(tuple(sorted(((r, c), tr, br, bl))))

answer2 = len(seen)
submit(answer2, part="b", day=3, year=2026)
