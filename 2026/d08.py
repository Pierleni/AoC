lines = open("./2026/input/d08.txt", 'r').read().splitlines()

seed = lines[0].split()[-1]
start = int(lines[1].split()[-1]) - 1
length = int(lines[2].split()[-1])

index = 0
ps_length = 1
while (len(seed) < (start + length)):
    cell = seed[index:index + ps_length][::-1] # rev
    seed += cell
    index += 1
    ps_length += 1

print(seed[start:start + length])