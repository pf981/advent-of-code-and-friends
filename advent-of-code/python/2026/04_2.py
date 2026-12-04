from aocd import get_data, submit


def is_valid(s: str, length: int) -> bool:
    for i in range(length):
        seen = {s[j] for j in range(i, len(s), length)}
        if not (len(seen) == 1 or (len(seen) == 2 and "?" in seen)):
            return False
    return True


def get_score(s: str) -> int:
    for length in range(1, len(s) + 1):
        if is_valid(s, length):
            break
    return length


inp = get_data(day=4, year=2026)

answer2 = get_score(inp.replace("\n", ""))
submit(answer2, part="b", day=4, year=2026)
