import time

st = time.process_time()

north = (-1,0)
east = (0,1)
south = (1,0)
west = (0,-1)

res = []

grid = {}
pipes = { 
            '|' : [north,south], 
            '-' : [west,east], 
            'L' : [north,east], 
            'J' : [north,west], 
            '7' : [south,west], 
            'F' : [south,east], 
            'S' : [north,east,south,west], 
            '.' : []
        }


def add(t1,t2):
    result = tuple(map(lambda i, j: i + j, t1, t2))
    return(result)

def sub(t1,t2):
    result = tuple(map(lambda i, j: i - j, t1, t2))
    return(result)



with open('input_10', 'r') as f:
    data = f.readlines()

for i, line in enumerate(data):
    for j, char in enumerate(line.strip()):
        grid[(int(i),int(j))] = char

# start finden
# start = {i for i in grid if grid[i] == 'S'} List comprehension liefert falschen index typ (set)
start = list(filter(lambda x: grid[x] == 'S', grid))[0]

print(grid[start], start)



for direction in pipes[grid[start]]:
    c = 1
    prev = start
    next = add(start,direction)
#    print(direction)
    while(True):
#        print(c,next,grid[next],pipes[grid[next]])
        back = sub(prev,next)
#        print(back, pipes[grid[next]])
        if back in pipes[grid[next]] and not next == start:
            newdir = pipes[grid[next]].copy()
            newdir.remove(back)
            if len(newdir) == 0:
                print('noloop')
                break        
            prev = next
            next = add(next,newdir[0]) 
            c +=1
        elif next == start:
            print('End')
            res.append(c)
            break
        else:
            print('noloop')
            break
            
#    print(next)

print(res)
print(int(res[0]/2))

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")