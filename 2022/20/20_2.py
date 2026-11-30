import time
from collections import deque

st = time.process_time()

key = 811589153



sum = i = 0


    

with open('input_20', 'r') as f:
    encrypt = [(i,int(v) * key) for i,v in enumerate(f)]

print(encrypt)
#for line in lines:
    
#    encrypt.append(int(line.strip()))

l = len(encrypt)


# print(encrypt)
decrypt = encrypt.copy()
for _ in range(10):
    for nr in encrypt:
        idx = decrypt.index(nr)
        new_idx = (idx + nr[1]) % (l-1)
        decrypt.insert(new_idx,decrypt.pop(idx))


# print(decrypt)
    

start = decrypt.index(list(filter(lambda n: n[1] == 0, decrypt))[0])
print(start)
for i in range(3):
    i += 1
    sum += decrypt[(start+i*1000)%l][1]


print(sum)
et = time.process_time()

print(f"Zeit: {(et-st)*1000}ms")