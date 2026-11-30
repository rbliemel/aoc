import json

ic = 0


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

for i in range(int(len(packets)/2)):
    if check(ppackets[2*i], ppackets[2*i+1]) < 0:
#        print(f"{i+1}:{check(ppackets[2*i], ppackets[2*i+1])}")
        ic = ic + i + 1
#        print(ic)
print(ic)

