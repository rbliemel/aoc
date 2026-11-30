import re

Div = 1

class Monkey:
    """Monkey class"""
    def __init__(self, name, bag, op, op2, div, target1, target2):
        self.name = name
        self.bag = bag
        self.inspectcounter = 0
        self.op2 = op2
        self.op = op
        self.div = div
        self.target1 = target1
        self.target2 = target2

    def __repr__(self):
        return self.name

    def append(self, item):
        self.bag.append(item)

    def clear(self):
        self.bag.clear()

    def inspect(self):
        worry = 0
        new = 0
        for item in self.bag:
            if self.op2 == "old":
                op2 = item
            else:
                op2 = int(self.op2)
            if self.op == "+":
                worry = item + op2
            if self.op == "*":
                worry = item * op2
            new = worry % Div
#            print(f"{worry} % {self.div}")
            if new % self.div == 0:
                monkeys[self.target1].append(new)
#                print(f"Monkey {self.name} wirft {new} zu monkey {self.target1}. Monkey {self.target1} Bag: {monkeys[self.target1].bag}.")
            else:
                monkeys[self.target2].append(new)
#                print(f"Monkey {self.name} wirft {new} zu monkey {self.target2}. Monkey {self.target2} Bag: {monkeys[self.target2].bag}.")
            self.inspectcounter += 1
        self.clear()

#            print(new)
#            print(item)
#    def catch_item(self, item)
#        self.bag.append(item)

#    def throw_item(self)

with open('input_11', 'r') as f:
    input = f.read()
s = re.split(r'[\n\n]', input)
m = int(len(s)/7)
monkeys = []
# Init Monkeys:
for j in range(m):
    bag = []
    name = s[j*7].strip(':')
    bag.extend(s[j*7+1].split(': ')[1].split(', '))
    bag = [int(i) for i in bag]
    op = s[j*7+2].split()[4]
    op2 = s[j*7+2].split()[5] 
    div = int(s[j*7+3].split()[3]) 
    target1 = int(s[j*7+4].split()[5]) 
    target2 = int(s[j*7+5].split()[5])
    monkey = Monkey(name, bag, op, op2, div, target1, target2)
#    for i in range(7):
#        print(s[i+7*j])
#    print('=======================================')
#    print(monkey)
#    print(monkey.bag) 
#    print(monkey.op)
#    print(monkey.op2)
#    print(monkey.div)
#    print(monkey.target1)
#    print(monkey.target2)
    monkeys.append(monkey)
    Div = Div * div 
# Rounds
for i in range(10000):
    for j in range(len(monkeys)):
#        print(f'Bag of {monkeys[j].name}:{monkeys[j].bag}')
        monkeys[j].inspect()

t = []
for i in range(m):
    t.append(monkeys[i].inspectcounter)
    c = sorted(t)
    
print(c[-2]*c[-1])
