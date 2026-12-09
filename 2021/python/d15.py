import heapq
from collections import deque

lines = open("./2021/python/input/d15.txt", 'r').read().splitlines()

matrix = [[int(lines[y][x]) for x in range(len(lines[y]))] for y in range(len(lines))]

target = (len(matrix)-1, len(matrix[0])-1)


start = (0, 0)

def dijkstra(matrix, start, target):
    h, w = len(matrix), len(matrix[0])
    dist = [[float('inf')] * w for _ in range(h)]
    dist[start[0]][start[1]] = 0

    que = [(0, start[0], start[1])]

    while que:
        cost, y, x = heapq.heappop(que)

        if (y, x) == target:
            return cost

        if (cost > dist[y][x]):
            continue

        for dy, dx in [(0, 1),(1, 0)]:
            ny, nx = y + dy, x + dx

            if not (0<=ny<h and 0<=nx<w):
                continue

            new_cost = cost + matrix[ny][nx]

            if (new_cost < dist[ny][nx]):
                dist[ny][nx] = new_cost
                heapq.heappush(que, (new_cost, ny, nx))

    return -1

matrix2 = [[0 for _ in range(len(matrix) * 5)] for _ in range(len(matrix) * 5)]
target2 = (len(matrix2)-1, len(matrix2[0])-1)
start = (0, 0)

for y in range(len(matrix)):
    for x in range(len(matrix[0])):
        for j in range(5):
            for i in range(5):
                cel = matrix[y][x]

                yy = y + (len(matrix) * j)
                xx = x + (len(matrix[0]) * i)

                val = ((cel + (j + i) - 1) % 9) + 1
                matrix2[yy][xx] = val

print(dijkstra(matrix, start, target))
print(dijkstra(matrix2, start, target2))