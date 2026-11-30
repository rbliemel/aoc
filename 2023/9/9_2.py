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
    f = 0
    first_elements = []
    values = line.strip().split(' ')
    while(len(values) > 0 and not all(v == 0 for v in values)):
        first_elements.append(int(values[0]))
        values = diff_val(values)


    first_elements = list(reversed(first_elements))

#    print(first_elements)

    for i in range(len(first_elements)):
        f = first_elements[i] - f    
       
#    print(f)
    sum += f
 
print(sum)

et = time.process_time()
print(f"Zeit: {(et-st)*1000}ms")