import time

st = time.process_time()

north = (-1,0)
east = (0,1)
south = (1,0)
west = (0,-1)

count = 0

res = []

points_of_loop = set()
points_of_grid = set()

grid = {}
pipes = { 
            '|' : [north,south], 
            '-' : [west,east], 
            'L' : [north,east], 
            'J' : [north,west], 
            '7' : [south,west], 
            'F' : [south,east], 
            'S' : [north,east,south,west],
#            'S' : [east, south, west],
            '.' : []
        }


def add(t1,t2):
    result = tuple(map(lambda i, j: i + j, t1, t2))
    return(result)

def sub(t1,t2):
    result = tuple(map(lambda i, j: i - j, t1, t2))
    return(result)



with open('input', 'r') as f:
    data = f.readlines()

for i, line in enumerate(data):
    for j, char in enumerate(line.strip()):
        grid[(int(i),int(j))] = char
        points_of_grid.add((int(i),int(j)))

# start finden
# start = {i for i in grid if grid[i] == 'S'} List comprehension liefert falschen index typ (set)
start = list(filter(lambda x: grid[x] == 'S', grid))[0]



final = False

for direction in pipes[grid[start]]:
    rot = {}
    stepped_points = set()
    c = 1
    prev = start
    next = add(start,direction)
#    print(direction)
    while(True):
#        print(c,next,grid[next],pipes[grid[next]])
        back = sub(prev,next)
#        print(back, pipes[grid[next]])
        if back in pipes[grid[next]] and not next == start:
            stepped_points.add(next)
            newdir = pipes[grid[next]].copy()
            newdir.remove(back)
            if len(newdir) == 0:

                break        
            if (back == north):
                rot[next] = 'down'  
            elif (back == south):
                rot[next] = 'up'  
            elif (newdir[0] == north):
                rot[next] = 'up'  
            elif (newdir[0] == south):
                rot[next] = 'down'
            else:
                rot[next] = 'egal'

            prev = next
            next = add(next,newdir[0]) 
            c +=1
        elif next == start:

            res.append(c)
            points_of_loop = stepped_points
            final = True
            break
        else:

            break
    if final:
        break        

points_of_loop.add(start)
rot[start] = 'up'

for point in points_of_grid.difference(points_of_loop):
    for s in range(point[1], j + 1):
        if (point[0],s + 1) in points_of_loop and rot[(point[0],s + 1)] == 'down':
            count += 1

            break
        elif (point[0],s + 1) in points_of_loop:
            break

print(count)

# for point in points_of_loop:
#    print(point,rot[point],grid[point])

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")