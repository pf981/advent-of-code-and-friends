import collections
import math

from aocd import get_data, submit

inp = get_data(day=1, year=2026)
counts = collections.Counter(inp.splitlines())
mc = counts.most_common(3)

answer1 = math.prod(int(m) for m, _ in mc)
submit(answer1, part="a", day=1, year=2026)
