import time
from collections import Counter

st = time.process_time()

mul = 1
sum = 0
games = []
cards = {'2':0x2,'3':0x3,'4':0x4,'5':0x5,'6':0x6,'7':0x7,'8':0x8,'9':0x9,'T':0xa,'J':0x1,'Q':0xc,'K':0xd,'A':0xe}

def compute_weight(string):
#    hand = 0
    weight = 0
    freq = Counter(string)
    if 5 in freq.values():
        weight = 0x6000000        
    elif 4 in freq.values() and 'J' in freq.keys():
        weight = 0x6000000
    elif 4 in freq.values():
        weight = 0x5000000
    elif 3 in freq.values() and len(freq) == 2 and 'J' in freq.keys():
        weight = 0x6000000
    elif 3 in freq.values() and 'J' in freq.keys():
        weight = 0x5000000
    elif 3 in freq.values() and len(freq) == 2:
        weight = 0x4000000                    
    elif 3 in freq.values():
        weight = 0x3000000
    elif 2 in freq.values() and len(freq) == 3 and 'J' in freq.keys():
        if freq['J'] == 2:
            weight = 0x5000000
        else:
            weight = 0x4000000            
    elif 2 in freq.values() and len(freq) == 3:
        weight = 0x2000000        
    elif 2 in freq.values() and  'J' in freq.keys():
        weight = 0x3000000
    elif 2 in freq.values():
        weight = 0x1000000
    elif 'J' in freq.keys():
        weight = 0x1000000

    digits = 0x100000
    for char in string:
        weight += cards[char] * digits
        digits /= 0x10
    return int(weight)


with open('input_7', 'r') as f:
    data = f.readlines()

for line in data:
    val = line.strip().split(' ')
    val.append(compute_weight(val[0]))
    games.append(val)

sorted_games = sorted(games, key=lambda x:int(x[2]))


for game in sorted_games:
    sum += mul*int(game[1])
    mul += 1

for x in sorted_games:
    print(x[0],x[2])
print(sum)
print(mul)
et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")