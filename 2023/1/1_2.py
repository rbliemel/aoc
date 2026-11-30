import time
import re

st = time.process_time()

sum = 0

dictionary = {'one':'1ne','two':'2wo','three':'3hree','four':'4our','five':'5ive','six':'6ix','seven':'7even','eight':'8ight','nine':'9ine'}

with open('input_1', 'r') as f:
    data = f.readlines()


for line in data:
    newline = ''
    for char in line:
        newline = newline + char
        for  key in dictionary.keys():
            newline = newline.replace(key,str(dictionary[key]))
    nr = re.findall(r'[0-9]', newline)
    sum += int(nr[0]+nr[-1])

print(sum)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")