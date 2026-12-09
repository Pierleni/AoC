data = open("input/d18.txt").read().splitlines()
L = 70
W = H = L + 1
kilobyte = 1024
sy, sx = 0, 0
ey, ex = L, L
walls = []
for d in data:
    a, b = d.split(',')
    walls.append((int(a), int(b)))

def inBound(y, x, k):
    return 0<=y<H and 0<=x<W and (x, y) not in walls[:k]

def bfs(sy, sx, ey, ex):
    q = [(sy, sx, [])]
    seen = set()

    while q:
        y, x, path = q.pop(0)

        if y == ey and x == ex:
            print(len(path))
            break
        
        if (y, x) in seen:
            continue
        
        seen.add((y, x))

        for (dy, dx) in [(0,1),(0,-1),(1,0),(-1,0)]:
            ny, nx = y + dy, x + dx
            if inBound(ny, nx, kilobyte):
                newpath =  path + [(ny, nx)]
                q.append((ny, nx, newpath))
bfs(sy, sx, L, L)


# def bfs2(sy, sx, ey, ex, k):
#     q = [(sy, sx, [])]
#     seen = set()
#     escaped = False

#     while q:
#         y, x, path = q.pop(0)

#         if y == ey and x == ex:
#             escaped = True
#             break
        
#         if (y, x) in seen:
#             continue
        
#         seen.add((y, x))

#         for (dy, dx) in [(0,1),(0,-1),(1,0),(-1,0)]:
#             ny, nx = y + dy, x + dx
#             if inBound(ny, nx, k):
#                 newpath =  path + [(ny, nx)]
#                 q.append((ny, nx, newpath))
    
#     if not escaped:
#         print("not reached")
#         print(walls[k-1])
#         exit()


# kilobyte = 2900
# while kilobyte != len(walls): # at 2980 (2979) (20,44) 
#     kilobyte += 1
#     bfs2(sy, sx, ey, ex, kilobyte)


def bfs2(sy, sx, ey, ex, k):
    q = [(sy, sx, [])]
    seen = set()
    escaped = False

    while q:
        y, x, path = q.pop(0)

        if y == ey and x == ex:
            escaped = True
            return None
        
        if (y, x) in seen:
            continue
        
        seen.add((y, x))

        for (dy, dx) in [(0,1),(0,-1),(1,0),(-1,0)]:
            ny, nx = y + dy, x + dx
            if inBound(ny, nx, k):
                newpath =  path + [(ny, nx)]
                q.append((ny, nx, newpath))

    return walls[k-1]

# binary search (dimezzo o raddoppio il limite in base al risultato)
kilobyte = 1024 
start = len(walls) // 2
kilobyte = start + ((len(walls) - start) // 2)

while True:    
    coord = bfs2(sy, sx, ey, ex, kilobyte)
    if coord == None:
        start = kilobyte
        kilobyte = start + ((len(walls) - start) // 2)
    else:
        kilobyte = start + ((kilobyte - start) // 2)
        if kilobyte == start:
            print(coord); exit()
        

