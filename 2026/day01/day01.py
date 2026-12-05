from collections import Counter

with open("day01_input.txt") as f:
    input = f.read().splitlines()


def part_one(input):
    a, b, c = (int(k) for k, _ in Counter(input).most_common(3))
    return a * b * c

def part_two(input):
    a, b, c = (int(k) for k, _ in Counter(input).most_common()[-3:])
    return a * b * c

print(part_one(input))
print(part_two(input))