# 7:49am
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
path = ""
instructions = {'r': 0, 'o': 0, 'y': 0, 'g': 0, 'b': 0, 'v': 0}
for i in route: instructions[i] += 1

# print(instructions)

while sum(instructions.values()) > 0:
	if instructions[curr] > 0:
		dist += distances[curr+curr]
		instructions[curr] -= 1
	else:
		best = ('z',0)
		for next in instructions.keys():
			if instructions[next] == 0: continue
			if distances[curr+next] > best[1]: best = (next, distances[curr+next])
		dist += best[1]
		curr = best[0]
		instructions[curr] -= 1
	path += curr
print(dist)
# print(path)