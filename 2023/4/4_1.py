import time
import re

st = time.process_time()

sum = 0

with open('input_4', 'r') as f:
    data = f.readlines()

for line in data:
    p1 = re.compile(r'Card.*: ([\d+\s+]+)\|([\s+\d+]+)')
    p2 = re.compile(r'\d+')
    m = p1.match(line)
    count = len(set(p2.findall(m[1])).intersection(set(p2.findall(m[2]))))
    if count > 0:
        sum += 2**(count-1)
print(sum)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")