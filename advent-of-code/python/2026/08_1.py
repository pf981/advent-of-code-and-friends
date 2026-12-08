from aocd import get_data, submit

inp = get_data(day=8, year=2026)
# inp = """Seed: abcde
# Password start: 60
# Password length: 8"""
lines = inp.splitlines()
seed = lines[0].split()[1]
start = int(lines[1].split()[2])
length = int(lines[2].split()[2])

# s = seed * 1000
s = seed
i = 0
len_add = 1
while len(s) < (start + length + 10):
    s += s[i : i + len_add][::-1]
    len_add += 1
    i += 1


answer1 = s[start - 1 : start - 1 + length]
_ = submit
submit(answer1, part="a", day=8, year=2026)
# answer1
# wrong answer: That's not the right answer.  If you're stuck, make sure you're using the full input data; there are also some general tips on the about page, or you can ask for hints on the subreddit.  Please wait one minute before trying again. [Return to Day 8]
# That's not the right answer.  If you're stuck, make sure you're using the full input data; there are also some general tips on the about page, or you can ask for hints on the subreddit.  Please wait one minute before trying again. [Return to Day 8]

# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccd
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeaccedceacbedeac
