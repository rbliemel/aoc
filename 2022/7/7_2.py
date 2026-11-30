import re

f = open('input_7','r')
count = 0
sum = 0
tree = []
small = []
sz ={} 
lines = f.readlines()
for line in lines:
	m = re.search('^\$ cd (.*)',line)
	if m:
		str = m.group(1)
		if str == "..":
			tree.pop()
		else:
			tree.append(str)	
			path = "".join(tree)
			if path not in sz.keys():
				sz.update({path:0})
		continue
	n = re.search('^(\d+) (.*)',line)
	if n:
		count = int(n.group(1))
		subdirs = []
		for path in tree:
			subdirs.append(path)
			subdir = "".join(subdirs)
			sz.update({subdir: sz.get(subdir) + count})				
need = 30000000 - (70000000 - sz.get("/"))
for k in sz.keys():
	if sz.get(k) >= need:
		small.append(sz.get(k))	
small.sort()
print(min(small))
f.close()
