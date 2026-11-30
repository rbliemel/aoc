import time

st = time.process_time()


voxels = set()
visited = set()

cx = set()
cy = set()
cz = set()
coord = []
temp = []

def getn(v):
    x,y,z = v
    return ((x-1,y,z),(x+1,y,z),(x,y-1,z),(x,y+1,z),(x,y,z-1),(x,y,z+1))

with open('input_18', 'r') as f:
    lines = f.readlines()

for line in lines:
    temp = (line.strip().split(','))
    coord.append(tuple(list(map(int, temp)))) # char to int for list temp   


for c in coord:
    cx.add(c[0])
    cy.add(c[1])
    cz.add(c[2])
    v = (c[0],c[1],c[2])
    voxels.add(v)



# get all voxels besides coord
# get min/max x,y,z
print(f"min x:{min(cx)-1},max x:{max(cx)+1}")
print(f"min y:{min(cy)-1},max y:{max(cy)+1}")
print(f"min z:{min(cz)-1},max z:{max(cz)+1}")

# get all voxel in box via bfs
# create start voxel:
start = (0,0,0)
# init visited




# init queue
queue = []
queue.append(start)
# print(voxels)
i = 0

while queue:
    v = queue.pop(0) 
    visited.add(v)
    vn = getn(v)
    for neighbor in vn:
        if min(cx)-1 <= neighbor[0] <= max(cx)+1 and min(cy)-1 <= neighbor[1] <= max(cy)+1 and min(cz)-1 <= neighbor[2] <= max(cz)+1 and neighbor not in visited and neighbor not in queue:
            if neighbor in voxels:
                i = i + 1
            else:
                queue.append(neighbor)


print(i)






et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")