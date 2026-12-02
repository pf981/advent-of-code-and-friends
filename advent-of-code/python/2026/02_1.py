from aocd import get_data, submit

inp = get_data(day=2, year=2026)
base = "roygbv" * 10000

i = 0
for c in inp:
    while True:
        i += 1
        if base[i] == c:
            break

answer1 = i
submit(answer1, part="a", day=2, year=2026)
