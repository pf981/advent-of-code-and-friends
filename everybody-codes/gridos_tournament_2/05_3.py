import itertools
import string

def generate_code() -> str:
    lines = []

    def p(s):
        lines.append(s)

    # Character encodes the available directions
    # Note that backtrack is an available direction if that backtrack leads
    # to a new untraversed direction

    # But how would that work for cycles? I guess you never traverse into an explored
    # square. You only ever backtrack into that square

    # Maybe you just need to store U, R, D, L in the tile.

    # I think you need to traverse the backtrack direction LAST.
    # So need to encode backtrack_direction+last_checked

    # (backtrack_direction, last_checked) -> ch
    # X means start point
    # Note that to backtrack, you need to flip backtrack_direction

    # When something is fully explored, just make it "#"
    m = dict(zip([(backtrack_direction, last_checked) for backtrack_direction in "XURDL" for last_checked in "URDL"], string.ascii_letters))
    m_rev = {v: k for k, v in m.items()}

    flip = {
        "U": "D",
        "R": "L",
        "D": "U",
        "L": "R",
    }

    p("HEADS A")
    p(f"START . U {m[("X", "U")]} U")

    for (backtrack_direction, last_checked), ch in m.items():
        if backtrack_direction == "X" and last_checked == "L":
            # Backtracked all the way to start and no more directions to check
            p(f"START {ch} STOP * S")
            continue

        # Check the next direction, or backtrack if out of non-backtracked directions

        # Backtrack
        if last_checked == "L" or (last_checked == "D" and backtrack_direction == "L"):
            # Place "#" and backtrack
            p(f"START {ch} START # {backtrack_direction}")
            continue

        # Check the next direction
        s = "URDL"
        new_dir = s[s.index(last_checked) + 1:].replace(backtrack_direction, "")[0]
        p(f"START {ch} {new_dir} {m[(backtrack_direction, new_dir)]} {new_dir}")

        print(f'{backtrack_direction=} {last_checked=} -> {new_dir=}')

    for state in "URDL":
        # New tiles
        back = flip[state]
        p(f"{state} . U {m[(back, "U")]} U")

        # Blockers
        for blocker in "".join(m.values()) + "#":
            p(f"{state} {blocker} START * {back}")

        # Targets
        p(f"{state} ? START + {back}")



    return "\n".join(lines)


if __name__ == "__main__":
    code = generate_code()
    with open("gridos_tournament_2/05_3.txt", "w", encoding="utf-8") as f:
        f.write(code)
