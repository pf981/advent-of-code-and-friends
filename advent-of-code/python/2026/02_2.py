import itertools

from aocd import get_data, submit

inp = get_data(day=2, year=2026)
# inp = "rybryb"

# it = itertools.cycle("roygbv")
x = "roygbv" * 10000


def get_cost(s):
    i = 0
    for c in s:
        while True:
            i += 1
            if x[i] == c:
                break
        # print(c, i)
    return i


answer2 = 0
for p in itertools.permutations(inp, len(inp)):
    s = "".join(p)
    answer2 = max(answer2, get_cost(s))

print(answer2)
# answer2 = ...
submit(answer2, part="b", day=2, year=2026)
