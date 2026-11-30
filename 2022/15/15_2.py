circles = []

def union(intervals):
    ret = []

    l = len(intervals)
    x1 = intervals[0][0]
    x2 = intervals[0][1]

    for i in range(l-1):
        if intervals[i+1][0] in range(x1,x2+1) and intervals[i+1][1] >= x2:
            x2 = intervals[i+1][1]
        elif intervals[i+1][0] in range(x1,x2+1) and intervals[i+1][1] < x2:
            x2 = x2
        else:
            ret.append([x1,x2])    
            x1 = intervals[i+1][0]
            x2 = intervals[i+1][1]

    if  intervals[l-1][0] in range(x1,x2+1) and intervals[l-1][1] >= x2:
        x2 = intervals[l-1][1]
    ret.append([x1,x2])
    return ret


def dist(s, b):
    return abs(s[0]-b[0]) + abs(s[1]-b[1])

def xvals(C):
    x = C[0][0]
    r = C[1]
    return x-r,x+r


def intersect (C,y):
    t0 = C[0][1]
    t1 = C[0][1] - C[1] 
    t2 = C[0][1] + C[1] 
    if y in range(t1,t0+1):
        d = y-t1
        return[C[0][0]-d,C[0][0]+d]
    elif y in range(t0+1,t2):
        d = t2-y
        return[C[0][0]-d,C[0][0]+d]
         

with open('input_15', 'r') as f:
    lines = f.readlines()

for line in lines:
    p = line.split()
    x = int((p[2].split('=')[1].strip(',')))
    y = int((p[3].split('=')[1].strip(':')))
    S = (x,y)
    x = int((p[8].split('=')[1].strip(',')))
    y = int((p[9].split('=')[1].strip(':')))
    B = (x,y)
    C = [S, dist(S,B)]
    circles.append(C)



for y in range(4000000):
    R = []
    for C in circles:
        ret = intersect(C,y)
        if ret:
            R.append(ret)

    R = (sorted(R))
    I = union(R)
    if(len(I)) > 1 and I[0][1]+1 != R[1][0]:
        print(4000000*(I[1][0]-1)+y)
