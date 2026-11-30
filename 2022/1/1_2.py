f = open('input_1', 'r')
i = 0
temp = 0
r = [0]
lines = f.readlines()
for line in lines:
        if len(line.strip()) > 0:
                temp     += int(line)
        else:
                r.append(temp)
                temp = 0
r.sort()
temp = r[len(r)-1] + r[len(r)-2] + r[len(r)-3]
print(temp)