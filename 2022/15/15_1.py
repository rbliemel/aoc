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


def radius(a, b):
    return abs(a[0]-b[0]) + abs(a[1]-b[1])

def xvals(C):
    x = C[0][0]
    r = C[1]
    return x-r,x+r


def intersect (C,r):
    t1 = C[0][1] - C[1] 
    t2 = C[0][1] + C[1] 
    if r in range(t1,t2):
        d = min(r-t1,t2-r)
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
    C = [S, radius(S,B)]
    circles.append(C)



R = []


for C in circles:
    ret = intersect(C, 2000000)
    if ret:
        R.append(ret)

R = (sorted(R))
R = union(R)



sum = 0
for r in R:
   sum = sum + r[1] + 1 - r[0]



print(sum-1)
