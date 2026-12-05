import collections

from aocd import get_data, submit

inp = get_data(day=5, year=2026)

buttons = inp.split()

q = collections.deque([0])  # [display, ...]
for _ in range(3):
    for _ in range(len(q)):
        display = q.popleft()

        for button in buttons:
            if button.startswith("[*"):
                a = int(button[2:-1])
                display2 = display * a
            elif button.startswith("[/"):
                a = int(button[2:-1])
                display2 = display // a
            elif "->" in button:
                a, b = button[1:-1].split("->")
                display2 = int(str(display).replace(a, b))
            elif button == "[oct]":
                display2 = int(oct(display)[2:])
            elif button == "[bksp]":
                if display < 10:
                    display2 = 0
                else:
                    display2 = int(str(display)[:-1])
            else:
                a = int(button[1:-1])
                display2 = int(str(display) + str(a))

            q.append(display2)

answer1 = sum(set(q))
submit(answer1, part="a", day=5, year=2026)
