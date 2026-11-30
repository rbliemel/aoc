import re
import itertools
import networkx as nx
import time

st = time.process_time()

valves={}
paths = {}
pressures = {}
visited = []
graph = nx.Graph()
pressure = {}
queue = []
timer = 26
flow = 0


def get_paths():
    for i in valves:
        for j in valves: 
            p=nx.shortest_path(graph, source=i, target=j)
            pl=nx.shortest_path_length(graph, source=i, target=j)
            paths[(i,j)] = (p,pl)
    for k in valves:
        p=nx.shortest_path(graph, source='AA', target=k)
        pl=nx.shortest_path_length(graph, source='AA', target=k)
        paths[('AA',k)] = (p,pl)





with open('input_16', 'r') as f:
    lines = f.readlines()

for line in lines:
    v = []
    m = re.match("Valve (\w+) .*=(\d+);.*valve(.*)", line)
    n, f = m[1], int(m[2])
    if not m[3][0] == 's':
        v.append((n,m[3].lstrip()))
    else:
        s = m[3].split()
        for i in range(1,len(s)):
            v.append((n,s[i].strip(',')))
    if f > 0:
        valves[n] = f
    graph.add_node(n,o=f)
    graph.add_edges_from(v)
dst = list(valves)


print(graph)
#print(graph.nodes)
#print(graph.edges)
#print(valves)
#print(src)
#print(dst)
get_paths()
#print(paths)

start = ('AA',timer,flow,set())

queue.append(start)
print(queue)

while(queue):
    valve = queue.pop(0)
#    print(queue)
    for n in dst:
#        print(f"{valve[0]},{n},{paths[(valve[0],n)][1]}")
        if paths[(valve[0],n)][1] > 0:
            timer = valve[1] - paths[(valve[0],n)][1] - 1
            if timer > 0:
#                print(n)
#                print(timer)
#                print(sum)
#                print(valveset)
                
                if n not in valve[3]:
                    valveset = valve[3].copy()
                    valveset.add(n)
#                   print(valveset)
            #       timer = timer - 1
                    sum = valve[2] + (timer)*valves[n]
#                    print((n,timer,sum,valveset))
                    queue.append((n,timer,sum,valveset))

                key = frozenset(valveset)
                if key not in pressures:
                    pressures[key] = sum
                elif pressures[key] < sum:
                    pressures[key] = sum
                
temp = []

for k in pressures.keys():
    for j in pressures.keys():
        if k.isdisjoint(j):
#            print(f"{k},{j}:{pressures[k]+pressures[j]}")
            temp.append(pressures[k]+pressures[j])
print(max(temp))
        
#    if vertices[v].f > 0:
#        temp.append(v)
#L = temp
#L.sort(key=lambda x: vertices[x].f, reverse=True)


et = time.process_time()

print(f"Zeit: {(et-st)*1000}ms")