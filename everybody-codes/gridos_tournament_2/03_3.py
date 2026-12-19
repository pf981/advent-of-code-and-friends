def generate_code() -> str:
    lines = []

    def p(s):
        lines.append(s)

    MAX_STACK = 11

    p("HEADS BA")
    p("START *! START ** SU")
    p("START *_ STACK_0 *X SU")

    for i in range(MAX_STACK):
        p(f"STACK_{i} >* STACK_{i + 1} ** RS")

    p("STACK_0 <* STACK_0 ** RS")
    for i in range(1, MAX_STACK + 1):
        p(f"STACK_{i} <* STACK_{i}_@_{i} ** RS")

    for i in range(MAX_STACK + 1):
        p(f"STACK_{i} _* NEXT ** LS")

    p("NEXT !* NEXT ** LS")
    p("NEXT _* START2 ** US")
    p("START2 _* START2 ** RS")
    p("START2 X* DOWN _* DS")
    p("START2 >* STACK_1 ** RS")
    p("START2 <* STACK_0 ** RS")

    p("DOWN >* DOWN ** DS")
    p("DOWN <* DOWN ** DS")
    p("DOWN #* LEFT _* US")
    p("LEFT >* LEFT ** LS")
    p("LEFT <* LEFT ** LS")
    p("LEFT _* VSTACK_0 ** RS")

    for i in range(MAX_STACK):
        p(f"VSTACK_{i} <* VSTACK_{i + 1} ** US")

    p("VSTACK_0 >* VSTACK_0 ** US")
    for i in range(1, MAX_STACK + 1):
        p(f"VSTACK_{i} >* VSTACK_{i}_@_{i} ** US")

    for i in range(MAX_STACK + 1):
        p(f"VSTACK_{i} _* VNEXT ** DS")

    p("VNEXT !* VNEXT ** DS")
    p("VNEXT _* VSTART2 ** RS")
    p("VSTART2 _* VCHECK ** US")
    p("VCHECK _* STOP ** SS")
    p("VCHECK >* VSTACK_0 ** US")
    p("VCHECK <* VSTACK_1 ** US")

    # Write n @s and return to state
    for i in range(1, MAX_STACK + 1):
        for n_ats in reversed(range(1, i + 1)):
            if n_ats - 1 == 0:
                p(f"STACK_{i}_@_{n_ats} ** STACK_{i} *@ SR")
                p(f"VSTACK_{i}_@_{n_ats} ** VSTACK_{i} *@ SR")
            else:
                p(f"STACK_{i}_@_{n_ats} ** STACK_{i}_@_{n_ats - 1} *@ SR")
                p(f"VSTACK_{i}_@_{n_ats} ** VSTACK_{i}_@_{n_ats - 1} *@ SR")

    return "\n".join(lines)


if __name__ == "__main__":
    code = generate_code()
    with open("gridos_tournament_2/03_3.txt", "w", encoding="utf-8") as f:
        f.write(code)
