f = open('input_5','r')
stacks = []
lc = 0
message = ""
for i in range(9):
	stack = []
	stacks.append(stack)
lines = f.readlines()
for line in lines:
	if (lc < 8):
		for j in range(9):
			if (line[1+4*j]) != ' ':
				stacks[j].insert(0,line[1+4*j])
		lc = lc + 1			
	elif (lc < 10):
		lc = lc + 1
	else:
		t = []
		cmd = line.split()
		c = int(cmd[1])
		v = int(cmd[3]) - 1
		z = int(cmd[5]) - 1
		for k in range(c):
			t.append(stacks[v].pop())
		for k in range(c):
			stacks[z].append(t.pop())
		lc = lc + 1	
f.close()
for s in stacks:
	message = message + s.pop()
print(message)
