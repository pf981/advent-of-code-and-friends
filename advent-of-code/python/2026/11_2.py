import re

from aocd import get_data, submit

inp = get_data(day=11, year=2026)

intervals = [(2026, 2026)]
for line in reversed(inp.splitlines()):
    d = int(re.findall(r"-?\d+", line)[0])
    mi = float("inf")
    op = "<"

    if "<" in line:
        op = "<"
        mi = int(re.findall(r"-?\d+", line)[-1])
    elif ">" in line:
        op = ">"
        mi = int(re.findall(r"-?\d+", line)[-1])

    if " - acc" in line:
        f = lambda a: d - a
    else:
        f = lambda a: a - d

    if op == "<":
        intervals2 = [(f(start), min(f(end), mi - 1)) for start, end in intervals]
        if " - acc" in line:
            intervals2 = [(end, start) for start, end in intervals2]
        intervals2.extend((max(start, mi), end) for start, end in intervals)
    else:
        intervals2 = [(max(f(start), mi + 1), f(end)) for start, end in intervals]
        if " - acc" in line:
            intervals2 = [(end, start) for start, end in intervals2]
        intervals2.extend((start, min(end, mi)) for start, end in intervals)

    # Merge intervals
    intervals2.sort()
    intervals.clear()
    cur_start = intervals2[0][0]
    cur_end = intervals2[0][1]
    for start, end in intervals2:
        if float("inf") in [start, end] or float("-inf") in [start, end]:
            continue
        if start > end:
            continue

        if start > cur_end + 1:
            intervals.append((cur_start, cur_end))
            cur_start, cur_end = start, end
        else:
            cur_end = max(cur_end, end)
    intervals.append((cur_start, cur_end))

answer2 = sum(end - start + 1 for start, end in intervals)
submit(answer2, part="b", day=11, year=2026)
