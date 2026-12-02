PATTERN = 'roygbv'

programs = [
    'obbvb',
    'roygbv',
    'vbgyor',
    'vvvvvv',
    'oroyoooyooroooryoyyrryryyoyoyovvrroooggogyygvooyyvgogoyvrogogooryvygyvoovogoygorogoggoovyyvgryryvovroooyvyoorvgyogryyyoyyvvogvgyoyyoogvgroyoyogyroogovyoogooyrvoggyrgyrgygyyrgogovggyovoooovrgvooogovoooyyvyovvyoroyygvrororrvoovovyryovoooyygoyvgggyyrvyoyvyoogovyyryrvgyyoovovoroooyovoyrovryyvoogooyggyvgryyvoyrgoyogvoovvgygryvyoyvoyoogygvryoogyoryyygoygvyvvoyyoyooryyovorvorooyoyoyooorvooogooryygygoooyvogovyovyooygrroyorvryvooyroyvgoyovyvygorrrvvgooygyyyyvvoogovyyyoyyrvvyyvyoyroorgyoyovyoovyvvogyyyyoyogvovrvgyryvooyvyyovgoroyvyooovoyvyyorvrroyryvyyoooovogyvvvoggyorovooyyovyrgyvyvyyvyyyoovoovrgooooovorvyyyooorroogggyyygoyoygyyvgyygyrovygyvorroovvooooooyyvyvoygryrogvoyvvoovgoyoyovvorooyovoyoyovyvyovrogogrooyvvgyvoyyyrgyrovrovgooyorygvoyooyoovygyroryvyovrooyvooyyrvrorvogyyoorgyvvyyyoryyrrygvrvovyvvroyoggvyrrovggggyyoogooggovyooyoroyyrvroyoovoyorogvyvyoryyroooogogyogyovogryygovroyvgoorryyvgygyoygoog',
]

for program in programs:
    current_position = 0
    for color in program:
        current_position += 1
        while PATTERN[current_position % len(PATTERN)] != color:
            current_position += 1

    print(current_position)

print()

# Part 2

from collections import Counter

# roygbvroygbv

programs = [
    'rybryb',
    'vrvbvg',
    'groovyyoyo',
    'roygbvroygbvroygbv',
    'oroyoooyooroooryoyyrryryyoyoyovvrroooggogyygvooyyvgogoyvrogogooryvygyvoovogoygorogoggoovyyvgryryvovroooyvyoorvgyogryyyoyyvvogvgyoyyoogvgroyoyogyroogovyoogooyrvoggyrgyrgygyyrgogovggyovoooovrgvooogovoooyyvyovvyoroyygvrororrvoovovyryovoooyygoyvgggyyrvyoyvyoogovyyryrvgyyoovovoroooyovoyrovryyvoogooyggyvgryyvoyrgoyogvoovvgygryvyoyvoyoogygvryoogyoryyygoygvyvvoyyoyooryyovorvorooyoyoyooorvooogooryygygoooyvogovyovyooygrroyorvryvooyroyvgoyovyvygorrrvvgooygyyyyvvoogovyyyoyyrvvyyvyoyroorgyoyovyoovyvvogyyyyoyogvovrvgyryvooyvyyovgoroyvyooovoyvyyorvrroyryvyyoooovogyvvvoggyorovooyyovyrgyvyvyyvyyyoovoovrgooooovorvyyyooorroogggyyygoyoygyyvgyygyrovygyvorroovvooooooyyvyvoygryrogvoyvvoovgoyoyovvorooyovoyoyovyvyovrogogrooyvvgyvoyyyrgyrovrovgooyorygvoyooyoovygyroryvyovrooyvooyyrvrorvogyyoorgyvvyyyoryyrrygvrvovyvvroyoggvyrrovggggyyoogooggovyooyoroyyrvroyoovoyorogvyvyoryyroooogogyogyovogryygovroyvgoorryyvgygyoygoog',
]

from collections import Counter

def distance(position, color):
    current_position = position + 1
    while PATTERN[current_position % len(PATTERN)] != color:
        current_position += 1
    return current_position - position

for program in programs:
    color_counts = Counter(program)
    # print(color_counts)
    current_position = 0
    while color_counts:
        d, color = max((distance(current_position, color), color) for color in color_counts)
        # print(d, color)
        color_counts[color] -= 1
        if color_counts[color] == 0:
            del color_counts[color]
        # print(color_counts)
        current_position += d
    print(current_position)