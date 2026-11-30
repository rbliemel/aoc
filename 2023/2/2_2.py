import time
import re

st = time.process_time()

sum = 0

# cubes = {'blue':14,'green':13,'red':12}
cubes = {}
with open('input_2', 'r') as f:
    data = f.readlines()


for line in data:
    cubes = {'blue':0,'green':0,'red':0}
    (game,draws) = line.split(':')
    game_id = game.split(' ')[1]
    results = draws.strip().split(';')
    for result in results:
        r = re.findall(r'(\d+) (\w+)', result)
        for c in r:
            if(cubes[c[1]] < int(c[0])):
                cubes[c[1]] = int(c[0])
    sum += int(cubes['blue'])*int(cubes['green'])*int(cubes['red'])
print(sum)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")