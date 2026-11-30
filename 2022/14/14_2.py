import re

c = 0
ls = []
vertices = {} 

class V:
    """Vertex class"""
    maxy = 0
    miny = 0
    maxx = 500
    minx = 500
    abyssed = 0
    def __init__(self, name, x, y, v):
        self.name = name
        self.x = x
        self.y = y
        self.v = v
#        self.adj = []
        if x < V.minx:
            V.minx = x
        if x > V.maxx:
            V.maxx = x
        if y < V.miny:
            V.miny = y
        if y > V.maxy:
            V.maxy = y 
    def __repr__(self):
        return self.name

    def check(self):
#        print(self)
        if self.v == '+' and vertices['x' + str(self.x+1) + 'y' + str(self.y+1)].v == 'o':
            V.abyssed = 1
            return                   
        if self.x in range(100, 700):
            ndl = 'x' + str(self.x-1) + 'y' + str(self.y+1)
            ndd = 'x' + str(self.x) + 'y' + str(self.y+1)
            ndr = 'x' + str(self.x+1) + 'y' + str(self.y+1)
            if ndd in vertices:
                ndd = vertices[ndd]
            else:
               self.v = '.'
               print(self)
               V.abyssed = 1
               return                
            if ndl in vertices:
                ndl = vertices[ndl]
            else:
                V.abyssed = 1
                self.v = '.'
                print(self)
                return
            if ndr in vertices:
                ndr = vertices[ndr]
            else:
                V.abyssed = 1
                self.v = '.'
                print(self)
                return
#            print(self)
            if ndd.v == '.':
                ndd.check()
            elif ndl.v == '.':
                ndl.check()
            elif ndr.v == '.':
                ndr.check()
            else:
                self.v = 'o'
                return
with open('input_14', 'r') as f:
    lines = f.readlines()

for line in lines:
    coord = []
    ls = [c.strip() for c in line.split('->')]
#    print(ls)
    for co in ls:
        coord.append([c.strip() for c in co.split(',')])

    for i in range(len(coord)-1):
        x1 = int(coord[i][0])
        x2 = int(coord[i+1][0])
        y1 = int(coord[i][1])
        y2 = int(coord[i+1][1])
    
#    print(coord[i])   
#    print(int(coord[i][0]))
        if y1 == y2:
            for j in range(abs(x1-x2)+1):
                v = V('x' + str(min(x1,x2) + j) + 'y' + str(y1),min(x1,x2) + j, y1, '#')
                vertices[v.name] = v
        if x1 == x2:
            for j in range(abs(y1-y2)+1):
                v = V('x' + str(x1) + 'y' + str(min(y1,y2) + j),x1, min(y1,y2) + j, '#')
                vertices[v.name] = v
 
s = V('x' + str(500) + 'y' + str(0), 500, 0, '+')
vertices[s.name] = s


minx = (V.minx)
maxx = (V.maxx)
miny = (V.miny)
maxy = (V.maxy)

print(maxy)

for i in range(100,700):
    v = V('x' + str(i) + 'y' + str(maxy+2), i, maxy+2, '#')
    vertices[v.name] = v


for j in range(miny, maxy+2):
#    print(j)
    for i in range(100,700):
#        print(i)
        if ('x' + str(i) + 'y' + str(j)) in vertices:
            pass
        else:
            v = V('x' + str(i) + 'y' + str(j), i, j, '.')
            vertices[v.name] = v
        i = i + 1
    j = j + 1


# Main Loop
while V.abyssed == 0:
#    print(V.abyssed)
    s.check()




# print temp field
C = []
for j in range(miny, maxy+3):
 #   print(j)
    r = ''
    for i in range(minx-5, maxx+5):
#        print(type(V.minx))
#        print(i)
        r = r + vertices['x' + str(i) + 'y' + str(j)].v
        i = i + 1
    C.append(r)
    j = j + 1
    print(r)



# 
for k,v in vertices.items():
    if v.v == 'o':
        c = c + 1
#    print(v.v)

print(c+1)