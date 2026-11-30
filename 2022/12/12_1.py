knots = {}

class V:
    """Vertex class"""
    def __init__(self, name, x, y ,v):
        self.name = name
        self.x = x
        self.y = y
        self.v = ord(v)
        self.adj = []

    def __repr__(self):
        return self.name

    def adjacent(self):
        """Build adjacencies"""
        check = 0
        nr = 'x' + str(self.x + 1) + 'y' + str(self.y)
        nl = 'x' + str(self.x - 1) + 'y' + str(self.y)
        nu = 'x' + str(self.x) + 'y' + str(self.y - 1)
        nd = 'x' + str(self.x) + 'y' + str(self.y + 1)
        if self.v == 83:
            check = 97
        else:
            check = self.v + 1
        if nr in knots.keys() and knots[nr].v <= check:
            self.adj.append(knots[nr])
        if nl in knots.keys() and knots[nl].v <= check:
            self.adj.append(knots[nl])
        if nd in knots.keys() and knots[nd].v <= check: 
            self.adj.append(knots[nd])
        if nu in knots.keys() and knots[nu].v <= check:
                self.adj.append(knots[nu])

def walk(graph, start, end):
    visited = []
    queue = [[start]]
    
    if start == end:
        return []

    while queue:
#        print(queue)
        path = queue.pop(0)
        node = path[-1]
        if node not in visited:
#            visited.append(node)
#            print(node.adj)
            for neighbor in node.adj:
#                queue.append(neighbor)
                new_path = list(path)
                new_path.append(neighbor)
                queue.append(new_path)
                if neighbor == end:
                    return new_path
# node visited
            visited.append(node)
    return []



with open('input_12', 'r') as f:
    lines = f.readlines()

# Build the vertices
j = 0
for line in lines:
    i = 0
    for char in line.strip():
        if ord(char) == 69:
            k = V('x' + str(i) + 'y' + str(j), i, j, chr(123))
            knots[k.name] = k
        else:
            k = V('x' + str(i) + 'y' + str(j), i, j, char)
            knots[k.name] = k
        i = i + 1
    j = j + 1
# Build adjacencies // check neighbor vertices if feasible then and to adj list
for k in knots.keys():
#    print(knots[k])
    knots[k].adjacent()

ends = []
# Get the start and end vertex 
start = knots[[key for key, val in knots.items() if val.v == ord('S')][0]]
for key,val in knots.items():
    if val.v == ord('b'):
        ends.append(knots[key])
    endE = knots[[key for key, val in knots.items() if val.v == 123][0]]
# print(start)
# print(end)
lp=[]
for end in ends:

#    print(walk(knots, start, end))
    lp.append(len(walk(knots, start, end)) - 1)
print(max(lp))

print(len(walk(knots, start, endE))-1)

# for k in knots.keys():
#    print(knots[k])
#    print(knots[k].adj)   
