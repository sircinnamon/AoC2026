# 7:52am
filename = "input.txt"
# filename = "example.txt"

counts = dict()
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		line = int(line)
		counts[line] = counts[line] + 1 if line in counts else 1
		line = f.readline().strip()
# print(counts)
top = list(counts.keys())
# print(top)
top.sort(key=lambda x: counts[x], reverse=True)
print(top[0]*top[1]*top[2])