from collections import deque
from heapq import heappush, heappop
            
def bfs(start, target, matrix):
    ans = 100_000_000
    que = deque([(start, 0, [start])])
    seen = set()
    
    while que:
        pos, dist, path = que.popleft()
             
        if pos == target:
            ans = min(ans, dist)
            continue
            
        for dy, dx in [(0,-1), (0,1), (-1,0), (1,0)]:
            ny, nx = pos[0] + dy, pos[1] + dx
            
            if not (0<=ny<len(matrix) and 0<=nx<len(matrix[0])):
                continue
            
            if matrix[ny][nx] == '#':
                continue
            
            if (ny, nx) in path:
                continue
                
            new_dist = dist + 1
            if (new_dist, ny, nx) in seen:
                continue
                
            new_path = path + [(ny, nx)]
            seen.add((new_dist, ny, nx))
            que.append(((ny, nx), new_dist, new_path))
            
    return ans
    
    
def bfs2(robots, shelters, matrix):
    start = tuple(sorted(robots))
    que = deque([(start, 0)])
    seen = {start}
    shelters = set(shelters)
    
    while que:
        positions, dist = que.popleft()
        
        if all(pos in shelters for pos in positions):
            return dist
            
        for dy, dx in [(-1,0),(0,-1),(1,0),(0,1)]:
            
            new_positions = []
            
            for y, x in positions:
                ny, nx = y + dy, x + dx
                
                if (not (0 <= ny < len(matrix) and 
                        0 <= nx < len(matrix[0])) or
                        matrix[ny][nx] == '#'):
                    new_positions.append((y, x))
                else:
                    new_positions.append((ny, nx))
                    
            new_state = tuple(sorted(new_positions))
            
            if (new_state in seen):
                continue
                
            seen.add(new_state)
            que.append((new_state, dist + 1))
            
    return -1
    
# def bfs2(robots, shelters, matrix):
    # H = len(matrix)
    # W = len(matrix[0])

    # directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    # # Convertiamo le coordinate in numeri interi
    # start = tuple(sorted(y * W + x for y, x in robots))
    # shelters = set(y * W + x for y, x in shelters)

    # # Distanze minime da uno shelter (BFS inversa)
    # distances = [float('inf')] * (H * W)
    # q = deque()

    # for s in shelters:
        # distances[s] = 0
        # q.append(s)

    # while q:
        # pos = q.popleft()
        # y, x = divmod(pos, W)

        # for dy, dx in directions:
            # ny, nx = y + dy, x + dx

            # if (0 <= ny < H and 0 <= nx < W
                    # and matrix[ny][nx] != '#'):

                # nxt = ny * W + nx

                # if distances[nxt] == float('inf'):
                    # distances[nxt] = distances[pos] + 1
                    # q.append(nxt)

    # # Precalcoliamo i movimenti possibili
    # moves = {}

    # for y in range(H):
        # for x in range(W):
            # if matrix[y][x] == '#':
                # continue

            # pos = y * W + x
            # options = []

            # for dy, dx in directions:
                # ny, nx = y + dy, x + dx

                # if (0 <= ny < H and 0 <= nx < W
                        # and matrix[ny][nx] != '#'):
                    # options.append(ny * W + nx)
                # else:
                    # options.append(pos)

            # moves[pos] = options

    # # Euristica A*
    # def heuristic(state):
        # return max(distances[p] for p in state)

    # if heuristic(start) == float('inf'):
        # return -1

    # # A*
    # heap = [(heuristic(start), 0, start)]
    # best = {start: 0}

    # while heap:
        # f, g, state = heappop(heap)

        # if g != best[state]:
            # continue

        # if all(p in shelters for p in state):
            # return g

        # for d in range(4):
            # new_state = tuple(sorted(moves[p][d] for p in state))

            # ng = g + 1

            # if ng < best.get(new_state, float('inf')):
                # best[new_state] = ng
                # h = heuristic(new_state)

                # heappush(heap, (ng + h, ng, new_state))

    # return -1
                    
                    

ans = 1 
ans2 = 1
step2 = 0
file = open("./input/d10.txt", 'r').read().split("\n\n")

for region in file:
    lines = region.splitlines()

    matrix = [[lines[y][x] for x in range(len(lines[y]))] for y in range(len(lines))]

    robots = []
    shelter = []
    for y in range(len(matrix)):
        for x in range(len(matrix[y])):
            if matrix[y][x] == '@':
                robots.append((y, x))
            if matrix[y][x] == 'S':
                shelter.append((y, x))
    steps = 0
    for i in range(len(robots)):
        steps += bfs(robots[i], shelter[i], matrix)
    ans *= steps
    
    ans2 *= bfs2(robots, shelter, matrix)

    
    
print(ans)    
print(ans2)
    
    
    