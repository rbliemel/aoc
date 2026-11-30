f = open('input_8','r')
s = [] 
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
for i in range(1,98):
    for j in range(1,98):
        r = []
        l = []
        d = []
        u = []
        for k in range(j,98):
            if trees[i][j] > trees[i][k+1]:
                r.append(trees[i][k+1])
            elif trees[i][j] <=  trees[i][k+1]:
                r.append(trees[i][k+1])
                break
        for k in range(j,0,-1):
            if trees[i][j] > trees[i][k-1]:
                l.append(trees[i][k-1])
            elif trees[i][j] <=  trees[i][k-1]:
                l.append(trees[i][k-1])
                break
        for k in range(i,98):
            if trees[i][j] > trees[k+1][j]:
                d.append(trees[k+1][j])
            elif trees[i][j] <=  trees[k+1][j]:
                d.append(trees[k+1][j])
                break
        for k in range(i,0,-1):
            if trees[i][j] > trees[k-1][j]:
                u.append(trees[k-1][j])
            elif trees[i][j] <= trees[k-1][j]:
                u.append(trees[k-1][j])
                break
        matrix[i][j] = len(u)*len(d)*len(l)*len(r)
for i in range(99):
    s.append(max((matrix[i])))

print(max(s))
