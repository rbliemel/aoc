f = open('input_3', 'r')
lines = f.readlines()
sum = 0
t = 0
lc = 0
s1 = set()
s2 = set()
for line in lines:
	t = int(len(line)-1)
	lc = lc + 1 	
	for i in range(t):
		s1.update(line[i])
	if (lc % 3) == 1:
		s2 = s1
		s1 = set()
	if (lc % 3) == 2:
		s2.intersection_update(s1) 
		s1 = set()
	if (lc % 3) == 0:
		s2.intersection_update(s1)
		c = s2.pop()
		s1 = set()
		s2 = set()
		if (ord(c)) > 96:
			sum = sum + ord(c) - 96
		else:
			sum = sum + ord(c) - 38

f.close()
print(sum)
