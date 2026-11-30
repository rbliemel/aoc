import time
import re

st = time.process_time()

linenr = 0
numbers = set()
symbols = set()
sum = 0

class N:
    def __init__(self,x1,x2,y,v) -> None:
        self.v = v
        self.x1 = x1
        self.x2 = x2
        self.y = y
        self.n = 0

    def __repr__(self):
        return str(self.v)

class S:
    def __init__(self,x,y,v) -> None:
        self.x = x
        self.y = y
        self.v = v
        self.adj = []
    def __repr__(self):
        return str(self.v)

with open('input_3', 'r') as f:
    data = f.readlines()


for line in data:
    search = re.compile(r'\d+')
    iterator = search.finditer(line)
    for m in iterator:
        nr = N(int(m.start()),int(m.end()),linenr,(int(m.group())))
        numbers.add(nr)
    search = re.compile(r'\*')
    iterator = search.finditer(line)
    for m in iterator:
        sym = S(int(m.start()),linenr,(m.group()))
        symbols.add(sym)
    linenr += 1

for number in numbers:
    for symbol in symbols:
        if symbol.y in range(number.y-1,number.y+2) and symbol.x in range(number.x1-1,number.x2+1):
            symbol.adj.append(number.v)

for symbol in symbols:
    if len(symbol.adj) == 2:
        sum += symbol.adj[0]*symbol.adj[1]  

print(sum)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")