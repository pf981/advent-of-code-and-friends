def generate_code() -> str:
    lines = []

    def p(s):
        lines.append(s)

    MAX_LEN = 20

    p("HEADS A")
    p("START = COUNT_0 * D")
    p("COUNT_0 _ NEXT * U")
    p("NEXT = START * R")
    p("START _ STOP * S")

    p("NEXT | NEXT * U")
    p("NEXT V NEXT * U")

    for i in range(MAX_LEN):
        p(f"COUNT_{i} | COUNT_{i + 1} * D")

    p("COUNT_1 V NEXT * U")  # Special case length 1, do nothing
    for i in range(2, MAX_LEN + 1):
        p(f"COUNT_{i} V COUNT_{i}_1 * D")

        for j in range(i - 1):
            p(f"COUNT_{i}_{j} V COUNT_{i}_{j + 1} * D")
        p(f"COUNT_{i}_{i - 1} V COUNT_{i}_0 * D")

    for i in range(2, MAX_LEN + 1):
        p(f"COUNT_{i}_0 _ NEXT * U")
        for j in range(1, i):
            d_extend = i - j
            d_trim = j
            if d_extend <= d_trim:
                j2 = j + 1 if j + 1 != i else 0
                # Extend
                p(f"COUNT_{i}_{j} _ COUNT_{i}_{j2} V D")
            else:
                # Trim
                p(f"COUNT_{i}_{j} _ TRIM_{i}_{j} * U")
                p(f"TRIM_{i}_{j} V TRIM_{i}_{j - 1} _ U")
                # if j - 1 != 0:
                #     p(f"TRIM_{i}_{j} V TRIM_{i}_{j - 1} _ U")
                # else:
                #     p(f"TRIM_{i}_{j} V NEXT _ U")

        p(f"TRIM_{i}_0 | PLACE_{i} * D")
        p(f"TRIM_{i}_0 V NEXT * U")

    for i in range(2, MAX_LEN + 1):
        p(f"PLACE_{i} _ PLACE_{i - 1} V D")
    p("PLACE_1 _ NEXT V U")

    # TODO: Make sure non zero after trim

    return "\n".join(lines)


if __name__ == "__main__":
    code = generate_code()
    with open("gridos_tournament_2/04_3.txt", "w", encoding="utf-8") as f:
        f.write(code)
