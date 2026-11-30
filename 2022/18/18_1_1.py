import time
voxels = set()

class Voxel():
    '''Voxel Class'''

    def __init__(self,x,y,z) -> None:
        self.x = x
        self.y = y
        self.z = z
        self.sixn = {(x-1,y,z):0,(x+1,y,z):0,(x,y-1,z):0,(x,y+1,z):0,(x,y,z-1):0,(x,y,z+1):0}

    def __repr__(self):
        return f"x:{self.x},y:{self.y},z:{self.z}"
    
    def vtuple(self):
        return (self.x,self.y,self.z)

    def sixn(self):
        return self.sixn


st = time.process_time()
coord = []
temp = []

with open('input_18', 'r') as f:
    lines = f.readlines()

for line in lines:
    temp = (line.strip().split(','))
    coord.append(tuple(list(map(int, temp)))) # char to int for list temp   


print(len(coord))

for c in coord:
    v = Voxel(c[0],c[1],c[2])
    voxels.add(v)

for v in voxels:
    for w in voxels:
        if w.vtuple() in v.sixn:
            v.sixn[w.vtuple()] = 1

i = 0
for vox in voxels:
    for k,v in vox.sixn.items():
        if v == 0: i = i + 1  
print(i)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")