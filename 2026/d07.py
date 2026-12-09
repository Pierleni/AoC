from collections import defaultdict

lines = open("./2026/input/d07.txt", 'r').read().splitlines()

diz = dict()

def search(point):
    for line in lines:
        line = line.split()

        if line[0] == point:
            # we already have it
            if point in diz:
                return diz[point]

            # at
            elif line[0] == point and line[2] == "at":
                a, b = line[3].split(',')
                diz[point] = (int(a), int(b))
                return diz[point]

            # from
            elif line[3] == "from":
                dy, dx = int(line[2].split(',')[0]), int(line[2].split(',')[1])
                pnt = search(line[4])
                aa, bb = pnt[0], pnt[1]
                diz[point] = (dy + aa, dx + bb)
                return diz[point]

            # between
            elif line[2] == "between":
                p1, p2 = search(line[3]), search(line[5])
                y1, x1 = p1[0], p1[1]
                y2, x2 = p2[0], p2[1]
                dy = (y1 - y2) // 2
                dx = (x1 - x2) // 2
                diz[point] = ((y1 - dy), (x1 - dx))
                return diz[point]

search("SHOVEL")
print(f"{diz['SHOVEL'][0]},{diz['SHOVEL'][1]}")