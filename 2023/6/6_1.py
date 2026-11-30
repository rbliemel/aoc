import time
import re

st = time.process_time()

product = 1
values = []


with open('input_6', 'r') as f:
    data = f.readlines()

for line in data:
    nr = re.findall(r'\d+', line)
    nr = [int(i) for i in nr]
    values.append(nr)

print(values)

races = list(zip(values[0],values[1]))

print(races)

for race in races:
    count = 0
    (duration,record) = race
    for press in range(duration+1):
        distance = press * (duration - press)
        if distance > record:
            print(distance)
            count += 1
    product *= count

print(product)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")