import time
import re

st = time.process_time()

values = []
count = 0

with open('input_6', 'r') as f:
    data = f.readlines()

for line in data:
    val = ''
    nr = re.findall(r'\d+', line)
    for x in nr:
        val = val + x     
    nr = int(val)
    values.append(nr)

print(values)

for press in range(values[0]+1):
    distance = press * (values[0] - press)
    if distance > values[1]:
        count += 1
print(count)



et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")