import re
import time

st = time.process_time()


blue = {}
seen = set()
cache = {}
c = 0
e = 1

def evaluate(t):
    pass

def buildrobot(t):
    pass

def collect(t):
    pass





with open('input_19', 'r') as f:
    lines = f.readlines()

for line in lines:
    robots = {}
    c = c + 1
    if c > 3: break

    p = line.split(':')[1].split(' ')
    robots[p[2]] = (int(p[5]),0,0)
    robots[p[8]] = (int(p[11]),0,0)
    robots[p[14]] = (int(p[17]),int(p[20]),0)
    robots[p[23]] = (int(p[26]),0,int(p[29]))
    blue[c] = robots

print(blue)

# Main loop
for bp in blue:
    seen.clear()
    nro = set()
    for i in list(blue[bp].items()):
        nro.add(i[1][0])
    print(nro)
    neededore = max(nro)
    startat = min(nro)
    neededclay = blue[bp]['obsidian'][1]
    neededobsidian = blue[bp]['geode'][2]
    m = 0
        #           (t[0], t[1],   t[2],   t[3],   t[4],   t[5],   t[6],   t[7]), t[8])
    start = (cycles, orobot, crobot, obrobot, grobot, ore, clay, obsidian, geode) =  (32-min(nro),1,0,0,0,min(nro),0,0,0) # init tuple
    stack = []
    stack.insert(0,start)
    while stack:
        t = stack.pop(0)
#        print(t)
        if t[0] > 0 and t not in seen:
            seen.add(t)
            r = [0] * 4
            for i in range(4):
                r[i] = t[5+i] + t[1+i]
                # Evaluate options/if ressources per round to build every option stop build ressource robot
            if t[5] >= blue[bp]['geode'][0] and t[7] >= blue[bp]['geode'][2]:
                    stack.insert(0,(t[0]-1, t[1],t[2],t[3],t[4]+1,r[0]-blue[bp]['geode'][0],r[1],r[2]-blue[bp]['geode'][2],r[3]))
            if t[3] < neededobsidian:
                if t[5] >= blue[bp]['obsidian'][0] and t[6] >= blue[bp]['obsidian'][1]:
                    stack.insert(0,(t[0]-1, t[1],t[2],t[3]+1,t[4],r[0]-blue[bp]['obsidian'][0],r[1]-blue[bp]['obsidian'][1],r[2],r[3]))         
            if t[2] < neededclay:
                if t[5] >= blue[bp]['clay'][0]:
                    stack.insert(0,(t[0]-1, t[1],t[2] + 1,t[3],t[4],r[0]-blue[bp]['clay'][0],r[1],r[2],r[3]))
            if t[1] < neededore:
                if t[5] >= blue[bp]['ore'][0]:        
                    stack.insert(0,(t[0]-1, t[1] + 1,t[2],t[3],t[4],r[0]-blue[bp]['ore'][0],r[1],r[2],r[3]))
            stack.insert(0,(t[0]-1, t[1],t[2],t[3],t[4],r[0],r[1],r[2],r[3])) 



    print(len(seen))
#    print(len(cache))
    temp = 0        
    for i in seen:
        if temp < i[4] + i[8]:
            temp = i[4] + i[8]
    e = e*temp
    print(temp)

print(e)






et = time.process_time()

print(f"Zeit: {(et-st)*1000}ms")