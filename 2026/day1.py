EXAMPLE_INPUT = [
    '57',
    '57',
    '55',
    '57',
    '76',
    '78',
    '57',
    '45',
    '43',
    '78',
    '43',
    '76',
    '43',
    '78',
    '57',
    '45',
    '57',
    '76',
    '43',
    '43',
    '76',
]

with open("input1.txt", "r") as file:
    puzzle_input = [line.strip() for line in file.readlines()]
    pass

# puzzle_input = EXAMPLE_INPUT

from collections import Counter
from math import prod

counts = Counter(puzzle_input)

print(prod(int(c[0]) for c in counts.most_common(3)))
print(prod(int(c[0]) for c in counts.most_common()[-3:]))

