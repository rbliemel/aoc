import re
import time
from sympy import solve
from sympy import sympify 

st = time.process_time()
op = {}

ev = ""

def recurse(monkey):

    if type(op[monkey]) == int:
        return op[monkey]
    else:
        parts = op[monkey].split() 
        op1 = recurse(parts[0])
        op2 = recurse(parts[2])
        return eval(str(op1) + parts[1] + str(op2)) 


def build(monkey):
    if monkey == 'humn':
        return 'x'
    elif type(op[monkey]) == int:
        return op[monkey]
    else:
        parts = op[monkey].split() 
        op1 = build(parts[0])
        op2 = build(parts[2])
        return ev + '(' + str(op1) + parts[1] + str(op2) + ')' 

def check(monkey):
    if monkey == 'humn':
        return 0
    elif type(op[monkey]) == int:
        return op[monkey]
    else:
        parts = op[monkey].split() 
        op1 = check(parts[0])
        op2 = check(parts[2])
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


# print(op['humn'])

#print(int(recurse('root')))
(part) = op['root'].split() 
#print(f"{part[0]}: {int(recurse(part[0]))} / {int(check(part[0]))}, {part[2]}: {int(recurse(part[2]))} / {int(check(part[2]))}")

if check(part[0]) == recurse(part[0]):
    print(solve(sympify(build(part[2])) - int(recurse(part[0]))))
else: print(solve(sympify(build(part[0])) - int(recurse(part[2])))) 

#
#print(opl)
#print(opr)


et = time.process_time()

print(f"Zeit: {(et-st)*1000}ms")