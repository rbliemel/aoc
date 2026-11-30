import re

def move(head):
    h = list(head)
    if direction == "R":
        h[1] = h[1] + 1
    if direction == "L":
        h[1] = h[1] - 1
    if direction == "U":
        h[0] = h[0] + 1
    if direction == "D":
        h[0] = h[0] - 1
    head = tuple(h)
    return head

def check(h, t, direction, moves):
    head = list(h)
    tail = list(t)
    if max(abs(head[0] - tail[0]),abs(head[1] - tail[1])) > 1:
        if head[0] == tail[0] and head[1] > tail[1]:
            tail = tail[0], tail[1] + 1
        elif head[0] == tail[0] and head[1] < tail[1]:
            tail = tail[0], tail[1] - 1
        elif head[0] > tail[0] and head[1] == tail[1]:
            tail = tail[0] + 1, tail[1]
        elif head[0] < tail[0] and head[1] == tail[1]:
            tail = tail[0] - 1, tail[1]
        elif head[0] > tail[0] and head[1] > tail[1]:
            tail = tail[0] + 1, tail[1] + 1
        elif head[0] > tail[0] and head[1] < tail[1]:
            tail = tail[0] + 1, tail[1] - 1
        elif head[0] < tail[0] and head[1] > tail[1]:
            tail = tail[0] - 1, tail[1] + 1
        elif head[0] < tail[0] and head[1] < tail[1]:
            tail = tail[0] - 1, tail[1] - 1
    h = tuple(head)
    t = tuple(tail) 
    moves.add(t)
    return h,t,moves

f = open('input_9','r')
k = [(0,0),(0,0),(0,0),(0,0),(0,0),(0,0),(0,0),(0,0),(0,0),(0,0)]
knotmoves = set()
tailmoves = set()
lines = f.readlines()
for motion in lines:
    m = re.match("(\w+) (\d+)", motion)
    direction = m[1]
    steps = int(m[2])
    for j in range(steps):
        k[0] = move(k[0])
        for i in range(10):
            if i < 8:
                k[i],k[i+1],knotmoves = check(k[i],k[i+1],direction,knotmoves)
            elif i == 8:
                k[i],k[i+1],tailmoves = check(k[i],k[i+1],direction,tailmoves)
#        print(f"Step{j+1}: Knoten:{k}")
f.close()
#print(tailmoves)
print(len(tailmoves))

