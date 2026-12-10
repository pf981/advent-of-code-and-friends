import collections

from aocd import get_data, submit


def next_state(
    robots: frozenset[tuple[int, int]], dr: int, dc: int
) -> frozenset[tuple[int, int]]:
    robots2 = set()
    for r, c in robots:
        r2 = r + dr
        c2 = c + dc

        if (r2, c2) not in valid_poss:
            r2, c2 = r, c
        robots2.add((r2, c2))

    return frozenset(robots2)


inp = get_data(day=10, year=2026)

answer2 = 1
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

    q = collections.deque([frozenset(robots)])
    seen = {frozenset(robots)}
    d = 0
    while q:
        li = sorted(q, key=lambda robots: sum(r + c for r, c in robots))
        q = collections.deque(li[-20_000:])

        for _ in range(len(q)):
            robots = q.popleft()

            if all(p in ends for p in robots):
                break

            for dr, dc in [(-1, 0), (0, -1), (0, 1), (1, 0)]:
                robots2 = next_state(robots, dr, dc)
                # Can't collide, so don't bother checking
                if robots2 in seen:
                    continue
                seen.add(robots2)
                q.append(robots2)

        else:
            d += 1
            continue
        break

    assert all(p in ends for p in robots)
    answer2 *= d

submit(answer2, part="b", day=10, year=2026)
