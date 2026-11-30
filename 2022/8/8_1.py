f = open('input_8','r')
s = 0
trees = []
matrix = []
lines = f.readlines()
for line in lines:
	a = []
	b = []
	for i in range(len(line)-1):
		a.append(int(line[i]))
		b.append(0)
	trees.append(a)
	matrix.append(b)
f.close()

for i in range(99):
	for j in range(99):
		v = 0
		c = []
		if j == 0:
			matrix[i][j] = 1
			continue
		for k in range(j):
			c.append(trees[i][k])
		if max(c) < trees[i][j]:	
			matrix[i][j] = 1

for i in range(99):
	for j in range(98,0,-1):
		v = 0
		c = []
		if j == 98:
			matrix[i][j] = 1
			continue
		for k in range(98,j,-1):
			c.append(trees[i][k])
		if max(c) < trees[i][j]:
			matrix[i][j] = 1	

for j in range(99):
	for i in range(99):
		v = 0
		c = []
		if i == 0:
			matrix[i][j] = 1
			continue
		for k in range(i):
			c.append(trees[k][j])
		if max(c) < trees[i][j]:	
			matrix[i][j] = 1

for j in range(99):
	for i in range(98,0,-1):
		v = 0
		c = []
		if i == 98:
			matrix[i][j] = 1
			continue
		for k in range(98,i,-1):
			c.append(trees[k][j])
		if max(c) < trees[i][j]:
			matrix[i][j] = 1	

for i in range(99):
    count = matrix[i].count(1)
    s = s + count
  
print(s)