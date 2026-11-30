import time
import re

st = time.process_time()

r = 0
maps = []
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
    m = p1.findall(line)
    if m and r > 1:
        start = int(m[1])
        end = int(m[1]) + int(m[2]) - 1
        op = int(m[0]) - int(m[1])
        maps[r-2].append((start,end,op))
maps.pop()


for seed in seeds:
    s = int(seed)
#    print(seed,':')
    for map in maps:
        for entry in map:
#            print(entry)
            (start,end,op) = (entry)
            if s in range(start,end + 1):
                s = s + op
                break
    loc.add(s)            
#        print(s)


# print(seeds)
print(min(loc))



et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")