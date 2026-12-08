from aocd import get_data, submit

inp = get_data(day=8, year=2026)
# inp = """Seed: abcde
# Password start: 60
# Password length: 8"""
lines = inp.splitlines()
seed = lines[0].split()[1]
start = int(lines[1].split()[2])
length = int(lines[2].split()[2])


# FIXME: Uncomment this
start += 100000000000000


len(seed)


def get_bl(i: int) -> int:
    assert i >= len(seed)
    l = 0
    r = 100_000_000

    # Make sure r is big enough
    assert len(seed) + r * (r + 1) // 2 > i
    assert len(seed) + l * (l + 1) // 2 <= i

    result = l
    while l <= r:
        m = (l + r) // 2
        if len(seed) + m * (m + 1) // 2 <= i:
            result = m
            l = m + 1
        else:
            r = m - 1
    return result + 1


# get_bl(5)
# get_bl(6)
# get_bl(19)
# get_bl(20)


# 10_000_000
def get_batch(i: int) -> tuple[int, int, int]:
    assert i >= len(seed)

    batch_length, batch_start, batch_offset = 0, 0, 0

    bl = get_bl(i)
    bs = len(seed) + bl * (bl - 1) // 2

    # Find greatest bl where
    #   len(seed) + 1 + 2 + ... + bl-1 + bl <= i
    # Then bs is len(seed) + 1 + 2 + ... + bl-1 + bl
    #
    # We know 1 + 2 + ... + n = n * (n + 1) // 2
    #
    # Might need to add 1 to bl later

    batch_length = bl
    batch_start = bs
    batch_offset = i - bs

    return (batch_length, batch_start, batch_offset)


# def get_batch(i: int) -> tuple[int, int, int]:
#     assert i >= len(seed)

#     batch_length, batch_start, batch_offset = 0, 0, 0
#     bs = len(seed)

#     for bl in itertools.count(1):
#         if bs + bl > i:
#             break
#         bs += bl
#         bl += 1

#     batch_length = bl
#     batch_start = bs
#     batch_offset = i - bs

#     return (batch_length, batch_start, batch_offset)


def resolve(i: int) -> str:
    if i < len(seed):
        return seed[i]

    batch_length, batch_start, batch_offset = get_batch(i)
    # print(f"{i=} {batch_length=} {batch_start=} {batch_offset=}")
    j = batch_length - batch_offset - 1  # Position in source after start

    return resolve(batch_length - 1 + j)


result = []
for i in range(start - 1, start + length - 1):
    result.append(resolve(i))
answer2 = "".join(result)
# print(get_batch(5))
# print(get_batch(6))
# print(get_batch(19))
# print(get_batch(20))
# print(get_batch(21))

# resolve(4)
# resolve(20)

# answer2 = s[start - 1 : start - 1 + length]
print(answer2)
_ = submit
submit(answer2, part="b", day=8, year=2026)
