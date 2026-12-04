with open("input3.txt", "r") as file:
    puzzle_input = [list(line.strip()) for line in file.readlines()]

# print(puzzle_input)

rows, cols = len(puzzle_input), len(puzzle_input[0])

number_of_squares = 0

for row in range(rows):
    for col in range(cols - 1):
        if puzzle_input[row][col] == "#":
            side_length = 1
            while row + side_length < rows and col + side_length < cols:
                if puzzle_input[row + side_length][col] == "#" and puzzle_input[row][col + side_length] == "#" and puzzle_input[row + side_length][col + side_length] == "#":
                    number_of_squares += 1
                side_length += 1

print(number_of_squares)

number_of_rotated_squares = 0

for row in range(rows):
    for col in range(cols - 1):
        if puzzle_input[row][col] == "#":
            for dc in range(1, cols - col):
                for dr in range(0, rows - row):
                    first = (row + dr, col + dc)
                    second = (first[0] + dc, first[1] - dr)
                    third = (second[0] - dr, second[1] - dc)
                    
                    if not(first[0] < rows and first[0] >= 0 and first[1] < cols and first[1] >= 0):
                        continue
                    if not(second[0] < rows and second[0] >= 0 and second[1] < cols and second[1] >= 0):
                        continue
                    if not(third[0] < rows and third[0] >= 0 and third[1] < cols and third[1] >= 0):
                        continue

                    if puzzle_input[first[0]][first[1]] == "#" and puzzle_input[second[0]][second[1]] == "#" and puzzle_input[third[0]][third[1]] == "#":
                        # print(puzzle_input[third[0]][third[1]])
                        # print(third)
                        # print(f"Found rotated square at ({row}, {col}) with side length {dc}")
                        # print(f"Coordinates: {(row, col)} {first}, {second}, {third}")
                        number_of_rotated_squares += 1 

print(number_of_rotated_squares)
