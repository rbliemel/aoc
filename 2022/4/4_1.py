f = open('input_4','r')
lines = f.readlines()
sum = 0
for line in lines:
	s1 = set()
	s2 = set() 
	pairs = line.split(",")
	a1 = pairs[0].split("-")
	a2 = pairs[1].split("-")
	for i in range(int(a1[0]),int(a1[1])+1):
			s1.add(i)
	for j in range(int(a2[0]),int(a2[1])+1):
			s2.add(j)
	if ((s2 <= s1)  or  (s1 <= s2)):
		sum = sum + 1
f.close()
print(sum)
