
def solve(part):
    lines = open("./2026/input/d04.txt", 'r').read().splitlines() if part == 1 else \
            open("./2026/input/d04.txt", 'r').read().replace('\n', '').splitlines()
    ans = 0
    for line in lines:
        for base in range(1, len(line)+1, 1):
            ok = True
            claimed = {i:None for i in range(base)}
            for i, char in enumerate(line):
                
                if line[i] == '?':
                    continue

                elif not claimed[i % base]:
                    claimed[i % base] = char
                elif claimed[i % base] != char:
                    ok = False
                    break
            if ok:
                ans += base
                break
    return ans

print(solve(1))
print(solve(2))







































# lines = open("2026/input/d04.txt", 'r').read().splitlines()

# ans1 = 0
# for line in lines:
#         for base in range(1, len(line)+1):
#                 valid = True
#                 claimed = {i : None for i in range(base)}
#                 for i, char in enumerate(line):
#                         if char == '?':
#                                 continue
#                         elif not claimed[i % base]:
#                                 claimed[i % base] = char
#                         elif claimed[i % base] != char:
#                                 valid = False
#                                 break
#                 if valid:
#                         ans1 += base
#                         break
# print(ans1)