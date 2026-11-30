f = open('input_6','r')
swsize = 4 # for solution part two swsize = 14 
data = f.read()
f.close()
for i in range(len(data)-swsize):
	sw = data[i:i+swsize]
	if len(set(sw)) == swsize:
		print(i + swsize) 
		break
