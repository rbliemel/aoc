import time
import re

st = time.process_time()

sum = 0



with open('input_9', 'r') as f:
    data = f.readlines()


def diff_val(array):
    result = []
#    print(array)
    for i in range(1,len(array)):
        diff = int(array[i]) - int(array[i-1])
        result.append(diff)
    return(result)


for line in data:
    sum_ele = 0    
    last_elements = []
    values = line.strip().split(' ')
    while(len(values) > 0 and not all(v == 0 for v in values)):
        last_elements.append(int(values[-1]))
        values = diff_val(values)
    for ele in last_elements:
        sum_ele += ele
#    print(sum_ele)
    sum += sum_ele
print(sum)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")