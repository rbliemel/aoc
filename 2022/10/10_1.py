import re

sum = 0
x = 1
cycle =  1
cycles = (20,60,100,140,180,220)
cmds = {}
f = open('input_10','r')
lines = f.readlines()
for line in lines:
    m = re.match("(\w+)\s*(-*\d*)",line)
    if m[1] == "noop":
        c,v = m[1],0
        cycle += 1
        cmds.update({cycle: x})
    else:
        c,v =m[1],int(m[2])
        cycle += 2
        x = x + v
        cmds.update({cycle: x})
f.close()
for i in range(len(cycles)):
    if cycles[i] in cmds.keys():
        sum = sum + (cmds.get(cycles[i])*cycles[i])
        i = i + 1
    else:
        sum = sum + (cmds.get(cycles[i]-1)*cycles[i])
        i = i + 1
print(sum)
