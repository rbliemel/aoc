import time
import re
from itertools import cycle

st = time.process_time()

map = {}
count = 0
move = ('AAA')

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



for instruction in instructions:
    count += 1
    if instruction == 'L':
        move = map[move][0]
    else:
        move = map[move][1]
    if move == 'ZZZ':
        break

print(count)

# print(map)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")