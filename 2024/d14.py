import re
from collections import defaultdict
from functools import reduce
from operator import mul

H = 103
W = 101
robots, speed = [], []

def draw(robots):
	for y in range(H):
		for x in range(W):
			print('1' if (x, y) in robots else '.', end='')
		print('\n')

def inBound(x, y, w1, w2, h1, h2):
	return w1<=x<w2 and h1<=y<h2

def bfs(y, x, H, W, robots):
	density = 0
	q = [(y, x)]
	seen = set()

	while q:
		py, px = q.pop(0)

		for d in [(1,0),(-1,0),(0,1),(0,-1)]:
			ny, nx = py + d[0], px + d[1]
			
			if (ny, nx) in seen: continue
			if inBound(nx, ny, 0, W, 0, H) and (nx, ny) in robots:
				q.append((ny, nx))
				seen.add((ny, nx))
				density += 1
	return density


data = open("./2024/input/d14.txt", 'r').read().splitlines()
for line in data:
	x, y, vx, vy = [int(x) for x in re.findall("-?\\d+", line)]
	robots.append((x, y))
	speed.append((vx, vy))

positions = defaultdict(int)
for s in range(7400):
	for i in range(len(robots)):
		x, y = robots[i]
		nx, ny = (speed[i][0] + x) % W, (speed[i][1] + y) % H
		robots[i] = (nx, ny)

	# par 1
	if s == 100:
		for robot in robots:
			positions[robot] += 1

		H2 = H // 2
		W2 = W // 2

		ans = 0
		a, b, c, d = 0, 0, 0, 0
		for (xx, yy), k in positions.items():
			if inBound(xx, yy, 0, W2, 0, H2): a += k
			if inBound(xx, yy, W2+1, W, 0, H2): b += k
			if inBound(xx, yy, 0, W2, H2+1, H): c += k
			if inBound(xx, yy, W2+1, W, H2+1, H): d += k
		print(reduce(mul, [a, b, c, d]))

	# part 2
	if s > 7300:
		for (x, y) in robots:
			density = bfs(y, x, H, W, robots)
			if density > 50:
				draw(robots)
				print("sec", s+1)
				break