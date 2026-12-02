import collections
import itertools

from aocd import get_data, submit

inp = get_data(day=2, year=2026)
base = "roygbv" * 10000


def get_cost(s: str) -> int:
    i = 0
    for c in s:
        while True:
            i += 1
            if base[i] == c:
                break
    return i


counts = collections.Counter(inp)

answer2 = 0
for p in itertools.permutations(counts, len(counts)):
    s = "".join(c * counts[c] for c in p)
    answer2 = max(answer2, get_cost(s))

submit(answer2, part="b", day=2, year=2026)
