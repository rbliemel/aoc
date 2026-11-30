f = open('input_2', 'r')
lines = f.readlines()
score= 0
X = 0
Y = 0
for line in lines:
	temp=line.split()
	if ((ord(temp[1]) == 89)):
		score = score + 3 + ord(temp[0]) - 64
	elif ((ord(temp[1]) == 90)):
		if ((ord(temp[0]) == 65)):
			score = score + 6 + 2
		elif ((ord(temp[0]) == 66)):
			score = score + 6 + 3
		elif ((ord(temp[0]) == 67)):
			score = score + 6 + 1
	elif ((ord(temp[1]) == 88)): 
		if ((ord(temp[0]) == 65)):
			score = score + 3
		elif ((ord(temp[0]) == 66)):
			score = score + 1
		elif ((ord(temp[0]) == 67)):
			score = score + 2

f.close()
print(score)
