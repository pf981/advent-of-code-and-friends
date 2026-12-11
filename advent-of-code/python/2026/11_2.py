from aocd import get_data, submit

inp = get_data(day=11, year=2026)

intervals = [(2026, 2026)]
for line in reversed(inp.splitlines()):
    match line.split():
        case "acc", "=", "acc", "+", d:
            d = int(d)

            intervals2 = [(start - d, end - d) for start, end in intervals]

        case "acc", "=", d, "-", "acc":
            d = int(d)

            intervals2 = [(d - end, d - start) for start, end in intervals]

        case "acc", "=", "acc", "+", d, "if", "acc", "<", mi:
            d = int(d)
            mi = int(mi)

            intervals2 = [
                (start - d, min(end - d, mi - 1)) for start, end in intervals
            ] + [(max(start, mi), end) for start, end in intervals]

        case "acc", "=", d, "-", "acc", "if", "acc", "<", mi:
            d = int(d)
            mi = int(mi)

            intervals2 = [
                (min(d - end, mi - 1), d - start) for start, end in intervals
            ] + [(max(start, mi), end) for start, end in intervals]

        case "acc", "=", "acc", "+", d, "if", "acc", ">", mi:
            d = int(d)
            mi = int(mi)

            intervals2 = [
                (max(start - d, mi + 1), end - d) for start, end in intervals
            ] + [(start, min(end, mi)) for start, end in intervals]

        case "acc", "=", d, "-", "acc", "if", "acc", ">", mi:
            d = int(d)
            mi = int(mi)

            intervals2 = [
                (d - end, max(d - start, mi + 1)) for start, end in intervals
            ] + [(start, min(end, mi)) for start, end in intervals]

        case _:
            assert False, line

    # Merge intervals
    intervals2.sort()
    intervals.clear()
    cur_start, cur_end = intervals2[0]
    for start, end in intervals2:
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
