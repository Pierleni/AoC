import time
start = time.perf_counter()

lines = open("./input/d03.txt", 'r').read().splitlines()
squares = 0
for y in range(len(lines)):
    for x in range(len(lines[y])):
        if lines[y][x] == '#':
            rd = min(len(lines)-y, len(lines)-x)
            
            for i in range(1, rd, 1):
                if (lines[y][x+i] == '#' and lines[y+i][x] == '#' and lines[y+i][x+i] == '#'):
                    squares += 1
print(squares)

# PART 2
points = set()
for y in range(len(lines)):
    for x in range(len(lines[y])):
        if lines[y][x] == '#':
            points.add((y, x))

squares = 0
for y in range(len(lines)):
    for x in range(len(lines[y])):
        if lines[y][x] == '#':
            dy = len(lines) - y
            dx = len(lines[0]) - x
            
            for j in range(dy):
                for i in range(1, dx):
                    y1 = y + j
                    x1 = x + i
                        
                    if (lines[y1][x1] == '#'):
                        y2 = y1 + i
                        x2 = x1 - j
                        y3 = y2 - j
                        x3 = x2 - i

                        if ((y2, x2) in points and (y3, x3) in points):
                            squares += 1
                        
print(squares)
end = time.perf_counter()
print(f"time {end-start:.6f}")
