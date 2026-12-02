import collections
import itertools

from aocd import get_data, submit


def get_cost(s):
    i = 0
    for c in s:
        while True:
            i += 1
            if x[i] == c:
                break
        # print(c, i)
    return i


inp = get_data(day=2, year=2026)
# inp = "rybryb"
# inp = "vrvbvg"

counts = collections.Counter(inp)

cur = "roygbv"
# it = itertools.cycle("roygbv")
# x = "roygbv" * 10000

answer = 0
for p in itertools.permutations(counts, len(counts)):
    print(p)
    s = "".join(c * counts[c] for c in p)
    answer = max(answer, get_cost(s))
print(answer)

# answer = 0
# for _ in range(len(inp)):
#     best_c = ""
#     best_d = 0
#     for c in counts:
#         if not counts[c]:
#             continue

#         d = cur.index(c) + 1
#         if d > best_d:
#             best_c = c
#             best_d = d

#     answer += best_d
#     cur = cur[d:] + cur[:d]

# print(answer)


# answer2 = 0
# for p in itertools.permutations(inp, len(inp)):
#     s = "".join(p)
#     answer2 = max(answer2, get_cost(s))

# print(answer2)
# # answer2 = ...
# submit(answer2, part="b", day=2, year=2026)
submit(answer, part="b", day=2, year=2026)
