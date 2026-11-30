import json
import functools

ic = []


def cmp(a ,b):
    return (a > b) - (a < b)

def check(a, b):
#    print(f"{a}, {type(a)},{b}, {type(b)}")
    if type(a) == list and type(b) == list:
        if len(a) == 0 and len(b) == 0:
            return 0
        k = 0
        if cmp(len(a),len(b)) < 0:
            if len(a) == 0:
                return - 1
            while k < (len(a)):
                r =  check(a[k],b[k])
                if r != 0:
                    return r
                k = k + 1
                if k == len(a):
                    return -1
        elif cmp(len(a),len(b)) > 0:
            if len(b) == 0:
                return 1
            while k < (len(b)+1):
                r =  check(a[k],b[k])
                if r != 0:
                    return r
                k = k + 1
                if k == len(b):
                    return 1
        else:
             while k < (len(a)):
                r =  check(a[k],b[k])
                if r != 0:
                    return r
                k = k + 1
                if k == len(a):
                    return r               
                
    elif type(a) == int and type(b) == list:
        t = []
        t.append(a)
        return(check(t,b))
    elif type(a) == list and type(b) == int:
        t = []
        t.append(b)
        return(check(a,t))
    elif type(a) == int and type(b) == int:
        return(cmp(a,b)) 

with open('input_13','r') as f:
    lines = f.readlines()

packets = []
ppackets = []
i = 0

for line in lines:
    if len(line.strip()) > 0:
            packets.append(line)

for p in packets:
    ppackets.append(json.loads(p))
ppackets.append([[2]])
ppackets.append([[6]])

sort = []
sort = sorted(ppackets, key=functools.cmp_to_key(check))

for i in range(len(sort)):
    if sort[i] == [[2]] or sort[i] == [[6]]:
       ic.append(i+1)
print(ic[0]*ic[1])
