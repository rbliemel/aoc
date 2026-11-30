import time
import re
from itertools import cycle
import math

st = time.process_time()

map = {}
paths = []
count = 0
loops = []

p = re.compile(r'(\w+) = \((\w+), (\w+)\)')
r = 0

with open('input_8', 'r') as f:
    data = f.readlines()

for line in data:
    if r == 0:
        instructions = cycle(line.strip())
        r += 1
    m = p.match(line.strip())
    if m:
        r += 1
        map[m[1]] = (m[2],m[3]) 


for key in map.keys():
    if key[-1] == 'A':
#   if key[-1] == 'Z' # are there loops?
        paths.append(key)

print(paths)


for path in paths:
    start = path
    count = 0
    for instruction in instructions:
        count += 1
        if instruction == 'L':
            path = map[path][0]
        else:
            path = map[path][1]
        if path[-1] == 'Z':
            print(start,':',count)
            loops.append(count)
            break
print(loops)
print(math.lcm(*loops))



et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")