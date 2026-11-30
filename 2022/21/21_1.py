import re
import time

st = time.process_time()
op = {}

def recurse(monkey):

    if type(op[monkey]) == int:
        return op[monkey]
    else:
        parts = op[monkey].split()
        op1 = recurse(parts[0])
        op2 = recurse(parts[2])
        return eval(str(op1) + parts[1] + str(op2)) 

with open('input_21', 'r') as f:
    lines = f.readlines()

for line in lines:
    m = re.match(r"(\w+): (\d+)",line)
    if m:
        op[m[1]] = int(m[2])
    else:    
        m = re.match(r"(\w+): (.*)",line)
        op[m[1]] = m[2] 





print(int(recurse('root')))

et = time.process_time()

print(f"Zeit: {(et-st)*1000}ms")