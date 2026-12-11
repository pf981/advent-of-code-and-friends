from aocd import get_data, submit

inp = get_data(day=11, year=2026)

acc = 2026
for line in inp.splitlines():
    if "if" in line:
        line = line + " else acc"
    acc = eval(line.removeprefix("acc = "))

answer1 = acc
_ = submit
submit(answer1, part="a", day=11, year=2026)
