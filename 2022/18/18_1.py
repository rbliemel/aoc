import time

st = time.process_time()


voxels = set()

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
    v = (c[0],c[1],c[2])
    voxels.add(v)

i = 0

for v in voxels:
    vn = getn(v)
    for w in vn:
        if w not in voxels: i = i + 1


print(i)



et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")