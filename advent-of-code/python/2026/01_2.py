import collections
import math

from aocd import get_data, submit

inp = get_data(day=1, year=2026)
counts = collections.Counter(inp.splitlines())
mc = counts.most_common()

answer2 = math.prod(int(m) for m, _ in mc[-3:])
submit(answer2, part="b", day=1, year=2026)
