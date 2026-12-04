inputStr = ''
with open('input/day2.txt', 'r') as f:
    inputStr = f.readline()[:-1]

colorIndex = { 'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5 }

# PART ONE

i = 0
lastColorIndex = 0
for char in inputStr:
    i += 6 - (lastColorIndex - colorIndex[char]) % 6
    lastColorIndex = colorIndex[char]

print('PART 1: %d' % i)

# PART TWO

colorCounter = dict()
for char in inputStr:
    colorCounter[char] = colorCounter.get(char, 0) + 1

i = 0
lastColorIndex = 0
for color in [ 'r', 'v', 'b', 'g', 'y', 'o' ]:
    if color not in colorCounter:
        continue
    i += 6 - (lastColorIndex - colorIndex[color]) % 6
    i += 6 * (colorCounter[color] - 1)
    lastColorIndex = colorIndex[color]

print('PART 2: %d' % i)
