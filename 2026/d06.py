import math
from collections import defaultdict

lines = open("./2026/input/d06.txt", 'r').read().splitlines()

# all_nums = set()
# for line in lines:
#     line = line.replace('-', ' ').replace(',', ' ')
#     nums = [int(n) for n in line.split()]
#     for n in nums: all_nums.add(n)
#     L = int(math.sqrt(len(all_nums)))
# print(L)

graph = defaultdict(set)
for line in lines:
    a, neighbours = line.split('-')
    a = int(a)

    for b in map(int, neighbours.split(',')):
        graph[a].add(b)
        graph[b].add(a)
#print(graph)

corners = {
    node for node in graph
    if len(graph[node]) == 2
}
seen = corners.copy()

while corners:
    center = corners

    corners = {
        neighbours
        for node in corners
        for neighbours in graph[node]
    } - seen
    seen.update(corners)
print(*center)