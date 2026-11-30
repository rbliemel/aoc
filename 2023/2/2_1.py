import time
import re

st = time.process_time()

sum = 0

# cubes = {'blue':14,'green':13,'red':12}
cubes = {}
with open('input_2', 'r') as f:
    data = f.readlines()


for line in data:
    count = 0
    (game,draws) = line.split(':')
    game_id = game.split(' ')[1]
    results = draws.strip().split(';')
    for result in results:
        cubes = {'blue':0,'green':0,'red':0}
        r = re.findall(r'(\d+) (\w+)', result)
        for c in r:
            cubes[c[1]] = c[0]
        if int(cubes['blue']) > 14 or int(cubes['green']) > 13 or int(cubes['red']) > 12:
            count = 1
    if(count == 0):
        sum += int(game_id)
print(sum)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")