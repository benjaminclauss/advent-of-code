'''
[A]: When pressed, appends A to the displayed value. (If the displayed value was 0, it is replaced with A instead.) So, if the screen currently shows 0, pushing [3] once would change the value to 3, and pushing it a second time would change the value to 33.
[*A]: When pressed, multiplies the displayed value by A. If the screen currently shows 0, pushing [*11] once would leave the value as 0; if the screen currently shows 123, pushing [*11] would change the value to 1353.
[/A]: When pressed, divides the displayed value by A, rounded down. If the screen currently shows 118, pushing [/7] would change the value to 16; pushing [/7] again would change the value to 2.
[A->B]: When pressed, replaces all instances of A in the displayed value with B. If the screen currently shows 101, pushing [1->8] would change the value to 808. If the screen currently shows 0, pushing [0->8] would change the value to 8.
[oct]: When pressed, replaces the displayed value with the digits of its octal representation. If the screen currently shows 123, pushing [oct] would change the value to 173; pushing [oct] a second time would change the value to 255.
[bksp]: When pressed, removes the rightmost digit of the displayed value. (If the displayed value only had one digit, the value becomes 0 instead.) If the screen currently shows 26, pushing [bksp] would change the value to 2; pushing [bksp] a second time would change the value to 0, and pushing [bksp] again would leave the value as 0.
'''

example_input = '[9] [*9] [/2] [1->9] [oct] [bksp]'
puzzle_input = '[9] [3] [0->4] [/3] [*6] [bksp] [*9] [oct] [1->9]'

buttons = puzzle_input.split(' ')

import re

possible_numbers = set([0])

for i in range(3):
    next_possible_numbers = set()
    for number in possible_numbers:
        for button in buttons:
            if re.match(r'\[\d+\]', button):
                digit = int(button[1:-1])
                if number == 0:
                    next_possible_numbers.add(digit)
                else:
                    next_possible_numbers.add(number * 10 + digit)
            elif re.match(r'\[\*\d+\]', button):
                multiplier = int(button[2:-1])
                next_possible_numbers.add(number * multiplier)
            elif re.match(r'\[\/\d+\]', button):
                divisor = int(button[2:-1])
                next_possible_numbers.add(number // divisor)
            elif re.match(r'\[\d+->\d+\]', button):
                from_digit, to_digit = map(int, button[1:-1].split('->'))
                new_number = int(str(number).replace(str(from_digit), str(to_digit)))
                next_possible_numbers.add(new_number)
            elif button == '[oct]':
                octal_number = int(oct(number)[2:])
                next_possible_numbers.add(octal_number)
            elif button == '[bksp]':
                if number < 10:
                    next_possible_numbers.add(0)
                else:
                    next_possible_numbers.add(number // 10)
            next_possible_numbers.add(number)
    print(f"After iteration {i+1}, possible numbers: {sorted(next_possible_numbers)}")
    possible_numbers = next_possible_numbers

print(sum(possible_numbers))

seen = set()
possible_numbers = set([0])

while len(possible_numbers) > 0:
    next_possible_numbers = set()
    for number in possible_numbers:
        for button in buttons:
            if re.match(r'\[\d+\]', button):
                digit = int(button[1:-1])
                if number == 0:
                    next_possible_numbers.add(digit)
                else:
                    next_possible_numbers.add(number * 10 + digit)
            elif re.match(r'\[\*\d+\]', button):
                multiplier = int(button[2:-1])
                next_possible_numbers.add(number * multiplier)
            elif re.match(r'\[\/\d+\]', button):
                divisor = int(button[2:-1])
                next_possible_numbers.add(number // divisor)
            elif re.match(r'\[\d+->\d+\]', button):
                from_digit, to_digit = map(int, button[1:-1].split('->'))
                new_number = int(str(number).replace(str(from_digit), str(to_digit)))
                next_possible_numbers.add(new_number)
            elif button == '[oct]':
                octal_number = int(oct(number)[2:])
                next_possible_numbers.add(octal_number)
            elif button == '[bksp]':
                if number < 10:
                    next_possible_numbers.add(0)
                else:
                    next_possible_numbers.add(number // 10)
            next_possible_numbers.add(number)
    possible_numbers = {number for number in next_possible_numbers if number not in seen and number <= 9999}
    seen.update(possible_numbers)
    print(f"After iteration, possible numbers: {sorted(possible_numbers)}")

print(sum(seen))