import re

sprite = 0
x = 0 
cycle =  1
cmds = {1:0}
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
for j in range (6):
    s = ''
    for i in range(40):
        if j*40 + i + 1 in cmds.keys():
            sprite = cmds.get(j*40 + i + 1)
        elif j*40 + i in cmds.keys():
            sprite = cmds.get(j*40 + i)
        else:
            sprite = cmds.get(j*40 + i - 2)
        if i in range(sprite,sprite+3):
            s = s + '#'
        else:
            s = s + '.'
    print(s)
