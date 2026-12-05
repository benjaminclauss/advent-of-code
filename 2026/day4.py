
with open("input4.txt", "r") as file:
    puzzle_input = [line.strip() for line in file.readlines()]

test_inputs = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???"
]

matches = {
    "rgbrgbrgbr": "rgbrgbrgbr",
    "rgbrgbrgbr": "rgb",
    "?rv": "vr",
    "?rv": "orv",
    "o??v???y": "ovyvo",
    "??bg?v??": "bvbg",
    "??b?????": "b",
    "???": "r",
}


def matches_pattern(s, pattern):
    for i in range(len(s)):
        if s[i] == '?':
            continue
        if pattern[i % len(pattern)] != s[i]:
            return False
    return True

# for s, pattern in matches.items():
#     print(f"Does '{s}' match the pattern '{pattern}'? {matches_pattern(s, pattern)}")

def minimum_instructions(s: str) -> int:
    # trimmed = s.lstrip('?').rstrip('?')
    # if len(trimmed) == 0:
    #     return 1
    # if len(trimmed) == 1:
    #     return 1

    candidates = set(s[0] if s[0] != '?' else c for c in 'roygbv')
    if any(matches_pattern(s, candidate) for candidate in candidates):
        return 1
    minimum_length = 1

    for char in s[1:]:
        minimum_length += 1
        if char != '?':
            candidates = set(candidate + char for candidate in candidates)
            for c in candidates:
                if matches_pattern(s, c):
                    return minimum_length
        else:
            new_candidates = set()
            for c in 'roygbv':
                for candidate in candidates:
                    new_candidates.add(candidate + c)
            candidates = new_candidates
            for candidate in candidates:
                if matches_pattern(s, candidate):
                    return minimum_length

for test_input in test_inputs:
    print(f"Test input: {test_input}")
    print(f"Minimum instructions needed: {minimum_instructions(test_input)}")

print(sum(minimum_instructions(test_input) for test_input in test_inputs))
print()

total = 0
for line in puzzle_input:
    print("Minimum instructions needed for line:", line)
    print("Result:", minimum_instructions(line))
    total += minimum_instructions(line)

print(total)

def matches_pattern_clever(s, pattern):
    taken = {}
    for i in range(len(pattern), len(s)):
        # print(f"Checking index {i}: s[i]={s[i]}, pattern[i % len(pattern)]={pattern[i % len(pattern)]}")
        # print(f"Current taken mapping: {taken}")
        if s[i] == '?':
            continue
        elif pattern[i % len(pattern)] == '?':
            if i % len(pattern) not in taken:
                taken[i % len(pattern)] = s[i]
            elif taken[i % len(pattern)] != s[i]:
                return False 
        elif s[i] != pattern[i % len(pattern)]:
            return False
    return True

def minimum_instructions_clever(s: str) -> int:
    for length in range(1, len(s) + 1):
        pattern = s[:length]
        # print(f"Checking pattern: {pattern} for string: {s}")
        if matches_pattern_clever(s, pattern):
            # print(f"Pattern {pattern} matches string {s}")
            return length

# for test_input in test_inputs:
#     print(f"Test input: {test_input}")
#     print(f"Minimum instructions needed (clever): {minimum_instructions_clever(test_input)}")
#     print()

total = 0
for line in puzzle_input:
    # print("Minimum instructions needed for line:", line)
    # print("Result:", minimum_instructions_clever(line))
    total += minimum_instructions_clever(line)
print(total)

print(minimum_instructions_clever(''.join(puzzle_input)))