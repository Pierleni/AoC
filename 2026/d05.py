from collections import deque

line = open("./2026/input/d05.txt", 'r').read()
buttons = line.split()

def push_button(r, button):
    b = button[1:-1]

    if len(b) == 1:                       #[A]
        return (r * 10) + int(b)
    elif len(b) == 2 and b[0] == '*':     #[*A]
        return r * int(b[1])
    elif len(b) == 2 and b[0] == '/':     #[/A]
        return r // int(b[1])
    elif b[1] == '-':                     #[A->B]
        return int(str(r).replace(b[0], b[3]))
    elif len(b) == 3:                     #[oct]
        return int(oct(int(r))[2:])
    elif len(b) == 4:                     #[bksp]
        return int(r // 10)
    else:
        False

# PART 1
que = deque([])
que.append((0, 0))  # number of buttons - result
ans1 = set()
while que:
    n, r = que.popleft()

    if n >= 3:
        continue

    #risultato con 3 buttons - lo salvo
    ans1.add(r)
    for button in buttons:
        rr = push_button(r, button)
        if rr:
            ans1.add(rr)
            que.append((n+1, rr))
print(sum(ans1))

# PART 2
que = deque([])
que.append((0, 0))
ans2 = set()
while que:
    n, r = que.popleft()
    if (r in ans2):
        continue
    ans2.add(r)
    for button in buttons:
        rr = push_button(r, button)
        if rr and len(str(rr)) <= 4:
            que.append((n+1, rr))
print(sum(ans2))