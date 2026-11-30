import time
import re

st = time.process_time()

sum = 0

with open('input_1', 'r') as f:
    data = f.readlines()

for line in data:
    nr = re.findall(r'[0-9]', line)
    sum += int(nr[0]+nr[-1])

print(sum)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")