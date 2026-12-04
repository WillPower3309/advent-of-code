import heapq
import math

idCounter = dict()

with open('input/day1.txt', 'r') as f:
    for line in f:
        num = int(line)
        idCounter[num] = idCounter.get(num, 0) + 1

pq = []
for num in idCounter:
    heapq.heappush(pq, (idCounter[num], num))

# PART ONE
top3 = [ num for _, num in heapq.nlargest(3, pq) ]
print('PART 1: %d' % math.prod(top3))

# PART TWO
bottom3 = [ num for _, num in heapq.nsmallest(3, pq) ]
print('PART 1: %d' % math.prod(bottom3))

