# 7:39am
filename = "input.txt"
# filename = "example.txt"

route = ""
points = "roygbv"
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		route = line
		line = f.readline().strip()

distances = {}
for a in range(len(points)):
	for b in range(len(points)):
		k = points[a] + points[b]
		distances[k] = (b-a)
		while distances[k] <= 0: distances[k] += 6
# print(distances)

curr = "r"
dist = 0
for instr in route:
	dist += distances[curr+instr]
	curr = instr

print(dist)