lines = open("./input/d11.txt", 'r').read().splitlines()

acc = 2026

def getValue(word):
    return acc if word == 'acc' else int(word)
    
def getCondition(c, op2, d):
    if op2 == '<': return c < d
    else: return c > d 

def parsInstr(line):
    line = line.split()
    a, op, b = getValue(line[2]), line[3], getValue(line[4])
    if len(line) == 5:
        return a + b if op == '+' else a - b
    else:
        c, op2, d = getValue(line[6]), line[7], getValue(line[8])
        if getCondition(c, op2, d):
            return a + b if op == '+' else a - b
        else:
            return acc

for line in lines:
    acc = parsInstr(line)
print(acc)


# ans2 = []
# for i in range(100_000_000):
    # acc = i
    # for line in lines:
        # acc = parsInstr(line)

    # if acc == 2026: ans2.append(i)
# print(len(ans2))



# B = [2026, 2027]

# for l in list(open("./input/d11.txt", 'r'))[::-1]:
#     x, op, y, *cond = l.split()[2:]

#     if op == '+': P = [b - int(y) for b in B]
#     if op == '-': P = [int(x)-b+1 for b in B[::-1]]

#     if not cond: B = P; continue

#     cmp, z = cond[2:]

#     L,R = (B, P) if cmp == '>' else (P, B)
#     cut = int(z) + (cmp == '>')

#     L = [b for b in L if b < cut]
#     R = [b for b in R if b > cut]
#     B = L + ([cut] if len(L+R) %2 else []) + R

# print(sum(B[1::2]) - sum(B[::2]))