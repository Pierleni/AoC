pos = 0;
part1 = 0
positions = "roygbv"

instr = open("./input/d02.txt", 'r').read()

for ins in instr:
    step = 0
    while positions[pos] != ins:
        pos = (pos + 1) % len(positions)
        step += 1 
    part1 += step if step != 0 else 6

print(part1)


pos = 0
part2 = 0
diz = {'r':6, 'v':5, 'b':4, 'g':3, 'y':2, 'o':1}
s_instr = sorted(instr, key=lambda x: diz[x], reverse=True)
for ins in s_instr:
    step = 0
    while positions[pos] != ins:
        pos = (pos + 1) % len(positions)
        step += 1 
    part2 += step if step != 0 else 6

print(part2)
