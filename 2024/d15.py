from collections import defaultdict

data = open("./2024/input/d15.txt",'r').read()
walls, barrels = [], []
maze = [[c for c in line]for line in data.split('\n\n')[0].splitlines()]
directions = [c for c in data.split('\n\n')[1].replace('\n','')]
dir = {'^':(-1,0), 'v':(1,0), '<':(0,-1), '>':(0,1)}

######## PART 1 #########

def display(maze):
    for y in range(len(maze)):
        for x in range(len(maze[y])):
            if (y, x) in walls: print('#', end='')
            elif (y, x) in barrels: print('O', end='')
            elif (y, x) == pos: print('@', end='')
            else: print('.',end='')
        print()

def move_barrels(np, dp, barrels):
    barrels_list = []
    while np in barrels:
        barrels_list.append(barrels.index(np))
        np = (np[0] + dp[0], np[1] + dp[1])
    return barrels_list

def solve(maze, pos):

    for d in directions:
        dy, dx = dir[d]
        ny, nx = pos[0] + dy, pos[1] + dx

        # a wall
        if (ny, nx) in walls: pass

        # a barrel
        elif (ny, nx) in barrels: 
            barrels_list = move_barrels((ny, nx), (dy, dx), barrels)
            last_barrels = barrels[barrels_list[-1]]
            last_next_pos = (last_barrels[0] + dy, last_barrels[1] + dx)
            if last_next_pos not in walls:
                for i in barrels_list:
                    barrels[i] = (barrels[i][0] + dy, barrels[i][1] + dx)
                pos = (ny, nx)
        # free space
        else: pos = (ny, nx)

    ans1 = 0
    for b in barrels:
        ans1 += 100 * b[0] + b[1]
    print(ans1)

for y in range(len(maze)):
    for x in range(len(maze[y])):
        if maze[y][x] == '#': walls.append((y, x))
        elif maze[y][x] == 'O': barrels.append((y, x))
        elif maze[y][x] == '@': pos = (y, x)
solve(maze, pos)


########## PART 2 ##########

def inBound(yy, xx, m):
    return 0<=y<len(m) and 0<=x<len(m[0])

maze2 = []
for y in range(len(maze)):
    row = []
    for x in range(len(maze[y])):
        if maze[y][x] == '#':
            row.append('#')
            row.append('#')
        elif maze[y][x] == '.':
            row.append('.')
            row.append('.')
        elif maze[y][x] == '@':
            row.append('@')
            row.append('.')
        elif maze[y][x] == 'O':
            row.append('[')
            row.append(']')
    maze2.append(row)

for y in range(len(maze2)):
    for x in range(len(maze2[y])):
        if maze2[y][x] == '@':
            sy, sx = y, x
            maze2[y][x] = '.'
            

for d in directions:
    dy, dx = dir[d]
    ny, nx = sy + dy, sx + dx
    
    if maze2[ny][nx] == '#': 
        continue

    elif maze2[ny][nx] == '.': 
        sy, sx = ny, nx

    elif maze2[ny][nx] in ['[', ']']:
        seen = set()
        q = [(sy, sx)]
        ok = True

        while q:
            y, x = q.pop(0)
            if (y, x) in seen:
                continue
            seen.add((y, x))
            yy, xx = y + dy, x + dx
            if maze2[yy][xx] == '#':
                ok = False
            elif maze2[yy][xx] == '[':
                q.append((yy, xx))
                q.append((yy, xx+1))
            elif maze2[yy][xx] == ']':
                q.append((yy, xx))
                q.append((yy, xx-1))

        if not ok:
            continue
        
        while len(seen) > 0:
            for (y, x) in sorted(seen):
                yy, xx = y + dy, x  + dx
                if (yy, xx) not in seen:
                    maze2[yy][xx] = maze2[y][x]
                    maze2[y][x] = '.'
                    seen.remove((y, x))
        sy, sx = sy + dy, sx + dx

ans2 = 0
for y in range(len(maze2)):
    for x in range(len(maze2[y])):
        if (maze2[y][x] == '['):
            ans2 += y * 100 + x
print(ans2)