treeMap = []

with open('input/day3.txt', 'r') as f:
    for line in f:
        treeMap.append(line[:-1])

treeLocations = set()
for y in range(len(treeMap)):
    for x in range(len(treeMap[0])):
        if treeMap[y][x] == '#':
            treeLocations.add((x, y))

numSquares = 0
for location in treeLocations:
    x, y = location
    for i in range(1, len(treeMap) - max(x, y)):
        if (x, y + i) in treeLocations and (x + i, y) in treeLocations and (x + i, y + i) in treeLocations:
            numSquares += 1

# PART ONE
print('PART 1: %d' % numSquares)
