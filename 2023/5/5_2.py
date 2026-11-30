import time
import re

st = time.process_time()

r = 0
maps = []
rmaps = []
loc = set()

p1 = re.compile(r'\d+')
p2 = re.compile(r'\D+')

with open('input_5', 'r') as f:
    data = f.readlines()

for line in data:
    if r == 0:
        seeds = p1.findall(line)
    m = p2.match(line.strip())
    if m:
        r += 1
        maps.append([]) 
        rmaps.append([])
    m = p1.findall(line)
    if m and r > 1:
        start = int(m[1])
        rstart = int(m[0])
        end = int(m[1]) + int(m[2]) - 1
        rend = int(m[0]) + int(m[2]) - 1
        op = int(m[0]) - int(m[1])
        rop = int(m[1]) - int(m[0])
        maps[r-2].append((start,end,op))
        rmaps[r-2].append((rstart,rend,rop))
maps.pop()
rmaps.pop()

seedranges=[(int(seeds[i]),int(seeds[i])+int(seeds[i+1])) for i in range(0,len(seeds)-1,2)]


c = 0
final = False
step = 10000

while(True):
    flag = 0

    s = c
    for map in reversed(rmaps):

        for entry in map:

            (start,end,op) = entry
            if s in range(start,end + 1):

                s = s + op
                flag += 1

                break
  
    for seedrange in seedranges:

        if flag > 0 and s in range(seedrange[0],seedrange[1]+1):
            final = True
            break

    if final and step == 1:
        print(c)
        break
    elif final:
        print(c)
        c = c - step
        step = int(step/100)
        final = False

    c += step


et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")