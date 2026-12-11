import re

from aocd import get_data, submit

inp = get_data(day=11, year=2026)
# inp = """acc = acc + 48 if acc < 460
# acc = 1538 - acc
# acc = 2109 - acc if acc > 1055
# acc = acc + 513
# acc = acc + -8 if acc > 1554
# acc = 3937 - acc
# acc = 4773 - acc if acc > 2385
# acc = acc + 1 if acc > 2380
# acc = 4765 - acc if acc < 2382
# acc = acc + -1 if acc < 2384
# acc = 4769 - acc if acc < 2385
# acc = acc + -359"""

lines = inp.splitlines()

# Maybe you could just check "significant" points and their neighbours, and midpoints between those points. Then a complete interval are two points in that compressed space which pass

significant_points = {2026}
for line in reversed(lines):
    op = line.split(" = ")[1].split(" if ")[0]
    for acc in significant_points.copy():
        significant_points.add(eval(op))

ps = set()
for p in significant_points:
    ps.add(p - 1)
    ps.add(p)
    ps.add(p + 1)

ps = sorted(ps)
ps_is_valid = []
for acc in ps:
    for line in inp.splitlines():
        if "if" in line:
            line = line + " else acc"
        acc = eval(line.removeprefix("acc = "))
    ps_is_valid.append(acc == 2026)


assert not ps_is_valid[0]
answer2 = 0
for start in range(1, len(ps)):
    if ps_is_valid[start - 1]:
        continue

    if not ps_is_valid[start]:
        continue

    for end in range(start + 1, len(ps)):
        if not ps_is_valid[end]:
            break
    print(start, end)
    answer2 += end - start + 1
print(answer2)

# intervals = [(2026, 2026)]
# for line in reversed(lines):
#     intervals2 = []

#     for lo, hi in intervals:
#         if "if" not in line:
#             d = int(re.findall(r"-?\d+", line)[0])

#             if line.endswith(" - acc"):
#                 # acc = d - acc
#                 intervals.append((d - hi, d - lo))

#                 # Suppose acc2 = d - acc1
#                 # acc2 in [0 1], d == 5
#                 # => acc1 in [4, 5]
#                 #            [d - hi = 5 - 1, d - lo = 5 - 0]
#             else:
#                 # acc = acc + d
#                 assert not line.endswith("acc")
#                 intervals.append((lo - d, hi - d))
#             continue

#         # >
#         # <
#         # - acc

#     # Merge intervals2
#     intervals = intervals2

# answer2 = sum(hi - lo + 1 for lo, hi in intervals)
# print(answer2)


# # Will need to merge intervals
# def count_solutions(i: int, lo: int, hi: int) -> int:
#     if lo > hi:
#         return 0
#     if i == -1:
#         return hi - lo + 1

#     if "if" not in line:
#         d = int(line.split()[-1])
#         return count_solutions(i - 1, lo - d, hi - d)


# answer2 = count_solutions(len(lines) - 1, 2026, 2026)

# for i, line in enumerate(inp.splitlines()):
#     acc_i = z3.Int(f"acc{i}")
#     # z3.If(X >= 0, X, -X)
#     if "if" in line:
#         line = line + " else acc"
#     acc = eval(line.removeprefix("acc = "))


# answer1 = 0
# print(answer1)
# answer1 = acc
_ = submit
submit(answer2, part="b", day=11, year=2026)
