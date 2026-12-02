import itertools

from aocd import get_data, submit

inp = get_data(day=2, year=2026)
# inp = "obbvb"

# it = itertools.cycle("roygbv")
x = "roygbv" * 10000

i = 0
for c in inp:
    while True:
        i += 1
        if x[i] == c:
            break
    print(c, i)

print(i)
answer1 = ...
# submit(answer1, part="a", day=2, year=2026)
