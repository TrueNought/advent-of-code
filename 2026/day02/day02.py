from collections import Counter

with open("day02_input.txt") as f:
    data = f.read().strip()

ref = {ch: i for i, ch in enumerate("roygbv")}


def step_distance(a, b):
    if a == b:
        return 6
    return (ref[b] - ref[a]) % 6


def part_one(data):
    distance = 0
    curr = "r"

    for ch in data:
        distance += step_distance(curr, ch)
        curr = ch

    return distance


def part_two(data):
    c = Counter(data)
    curr = "r"
    distance = 0

    while c:
        best = max(c, key=lambda ch: step_distance(curr, ch))
        distance += step_distance(curr, best)
        distance += (c[best] - 1) * 6
        curr = best
        del c[best]

    return distance


print(part_one(data))
print(part_two(data))