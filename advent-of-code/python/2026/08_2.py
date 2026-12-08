from aocd import get_data, submit

inp = get_data(day=8, year=2026)

lines = inp.splitlines()
seed = lines[0].split()[1]
start = int(lines[1].split()[2])
length = int(lines[2].split()[2])

start += 100000000000000


def get_bl(i: int) -> int:
    assert i >= len(seed)
    lo = 0
    hi = 100_000_000

    assert len(seed) + hi * (hi + 1) // 2 > i
    assert len(seed) + lo * (lo + 1) // 2 <= i

    result = lo
    while lo <= hi:
        mi = (lo + hi) // 2
        if len(seed) + mi * (mi + 1) // 2 <= i:
            result = mi
            lo = mi + 1
        else:
            hi = mi - 1
    return result + 1


def get_batch(i: int) -> tuple[int, int, int]:
    assert i >= len(seed)

    batch_length = get_bl(i)
    batch_start = len(seed) + batch_length * (batch_length - 1) // 2
    batch_offset = i - batch_start

    return (batch_length, batch_start, batch_offset)


def resolve(i: int) -> str:
    if i < len(seed):
        return seed[i]

    batch_length, _, batch_offset = get_batch(i)
    j = batch_length - batch_offset - 1
    return resolve(batch_length - 1 + j)


result = []
for i in range(start - 1, start + length - 1):
    result.append(resolve(i))
answer2 = "".join(result)
submit(answer2, part="b", day=8, year=2026)
