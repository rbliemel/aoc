f = open('input_3', 'r')
lines = f.readlines()
sum = 0
t = 0
for line in lines:
	s1 = set()
	s2 = set() 
	t = int((len(line)-1) / 2)	
	for i in range(t):
		s1.update(line[i])
		s2.update(line[i+t])
	s2.intersection_update(s1)
	c = s2.pop()
	if (ord(c)) > 96:
		sum = sum + ord(c) - 96
	else:
		sum = sum + ord(c) - 38
f.close()
print(sum)
