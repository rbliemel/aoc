import re

f = open('input_9','r')
head = (0,0)
tail = (0,0)
headmoves = set()
tailmoves = set()
headmoves.add(head)
tailmoves.add(tail)
lines = f.readlines()
for motion in lines:
    m = re.match("(\w+) (\d+)", motion)
    direction = m[1]
    steps = int(m[2])
    for i in range(int(steps)):
        h = list(head)
        t = list(tail)
        if direction == "R":
            h[1] = h[1] + 1
            if h[1] - t[1] > 1:
                t[1] = t[1] + 1
                t[0] = h[0]
        if direction == "L":
            h[1] = h[1] - 1
            if t[1] - h[1] > 1:
                t[1] = t[1] -1
                t[0] = h[0]
        if direction == "U":
            h[0] = h[0] + 1
            if h[0] - t[0] > 1:
                t[0] = t[0] + 1
                t[1] = h[1]
        if direction == "D":
            h[0] = h[0] - 1
            if t[0] - h[0] > 1:
                t[0] = t[0] - 1
                t[1] = h[1]
        head = tuple(h)
        tail = tuple(t)
        headmoves.add(head)
        tailmoves.add(tail)
f.close()
#print(tailmoves)
print(len(tailmoves))

