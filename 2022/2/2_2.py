f = open('input_2', 'r')
lines = f.readlines()
score= 0
X = 0
Y = 0
A = 0
for line in lines:
	temp=line.split()
	if ((ord(temp[1]) - ord(temp[0])) == 23):
		score = score + 3 + ord(temp[1]) - 87
	elif ((ord(temp[1]) - ord(temp[0])) == 24):
		score = score + 6 + ord(temp[1]) - 87
	elif ((ord(temp[1]) - ord(temp[0])) == 21):
		score = score + 6 + ord(temp[1]) - 87
	else:
		score = score  + ord(temp[1]) - 87
f.close()
print(score)
