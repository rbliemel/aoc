import time
import re

st = time.process_time()

sum = 0
cards = []

with open('input_4', 'r') as f:
    data = f.readlines()

for line in data:
    if len(cards) > 0:
        mul = cards.pop(0) + 1
    else:
        mul = 1
    sum = sum + mul 
    p1 = re.compile(r'Card.*: ([\d+\s+]+)\|([\s+\d+]+)')
    p2 = re.compile(r'\d+')
    m = p1.match(line)
    count = len(set(p2.findall(m[1])).intersection(set(p2.findall(m[2]))))
    for j in range(mul):
        for i in range(count):
            if len(cards) > i:
                cards[i] += 1
            else:
                cards.append(1)
print(sum)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")