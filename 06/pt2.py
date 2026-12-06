# 9:15am
import re
import math
from collections import deque
filename = "input.txt"
# filename = "example.txt"

graph = {}
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		match = re.match(r"(\d+)-(.*)", line)
		k = int(match.group(1))
		v = set(map(int, match.group(2).split(",")))
		# print(k, list(v))
		if k not in graph:
			graph[k] = set()
		graph[k] = graph[k].union(v)
		for val in v:
			if val not in graph:
				graph[val] = set()
			graph[val].add(k)

		line = f.readline().strip()

def gridget(grid, x, y):
	if x < 0: return -1
	if x > len(grid)-1: return -1
	if y < 0: return -1
	if y > len(grid)-1: return -1
	return grid[y][x]

def collect_neighbors(grid, coord):
	out = set()
	out.add(gridget(grid, coord[0]+1, coord[1]))
	out.add(gridget(grid, coord[0]-1, coord[1]))
	out.add(gridget(grid, coord[0], coord[1]+1))
	out.add(gridget(grid, coord[0], coord[1]-1))
	out.remove(-1)
	return out

gridsize = int(math.sqrt(len(graph)))
corner = list(filter(lambda k: len(graph[k]) == 2, graph))[0]
grid = [[-1 for x in range(gridsize)] for y in range(gridsize)]
placed = set([corner])
# print(graph)
# print(corner, gridsize)
grid[0][0] = corner
solvable = deque([(0,1), (1,0)])
while len(solvable):
	curr = solvable.popleft()
	if grid[curr[1]][curr[0]] != -1: continue
	neighbors = collect_neighbors(grid, curr)
	# print(grid)
	# print(curr)
	if (curr[0] == 0 or curr[0] == gridsize-1) and (curr[1] == 0 or curr[1] == gridsize-1):
		# corner
		options = list(filter(lambda k: (len(graph[k].intersection(neighbors)) >= 1 and len(graph[k]) == 2 and k not in placed), graph))
		grid[curr[1]][curr[0]] = options[0]
		# print("place {} at {}".format(options[0], curr))
		placed.add(options[0])
		if(curr[0]<gridsize-1):
			solvable.append((curr[0]+1, curr[1]))
		if(curr[1]<gridsize-1):
			solvable.append((curr[0], curr[1]+1))
	elif curr[0] == 0 or curr[0] == gridsize-1 or curr[1] == 0 or curr[1] == gridsize-1:
		options = list(filter(lambda k: (len(graph[k].intersection(neighbors)) >= 1 and len(graph[k]) == 3 and k not in placed), graph))
		grid[curr[1]][curr[0]] = options[0]
		# print("place {} at {}".format(options[0], curr))
		placed.add(options[0])
		if(curr[0]<gridsize-1):
			solvable.append((curr[0]+1, curr[1]))
		if(curr[1]<gridsize-1):
			solvable.append((curr[0], curr[1]+1))
	else:
		options = list(filter(lambda k: (len(graph[k].intersection(neighbors)) == 2 and len(graph[k]) == 4 and k not in placed), graph))
		grid[curr[1]][curr[0]] = options[0]
		# print("place {} at {}".format(options[0], curr))
		placed.add(options[0])
		if(curr[0]<gridsize-1):
			solvable.append((curr[0]+1, curr[1]))
		if(curr[1]<gridsize-1):
			solvable.append((curr[0], curr[1]+1))
# print(grid)

expected_coords = {
	1: (47,30),
	2: (29,59),
	3: (56,35)
}

coords = {}
for y in range(gridsize):
	for x in range(gridsize):
		if grid[y][x] in [1,2,3,2026] :
			coords[grid[y][x]] = (x,y)
while coords[2] != expected_coords[2] or coords[3] != expected_coords[3]:
	if (coords[1][0] - coords[2][0]) == (expected_coords[1][0] - expected_coords[2][0])*-1:
		for k in coords:
			coords[k] = ((gridsize-1)-coords[k][0], coords[k][1])

	if (coords[1][1] - coords[2][1]) == (expected_coords[1][1] - expected_coords[2][1])*-1:
		for k in coords:
			coords[k] = (coords[k][0], (gridsize-1)-coords[k][1])
	# offset to expected
	dx = expected_coords[1][0] - coords[1][0]
	dy = expected_coords[1][1] - coords[1][1]
	for k in coords:
		coords[k] = (coords[k][0]+dx, coords[k][1]+dy)

	if coords[2] != expected_coords[2] or coords[3] != expected_coords[3]:
		for k in coords:
			coords[k] = (coords[k][1], gridsize-1-coords[k][0])


# coords end up mirrored (checked manually x_x)
# for k in coords:
# 	coords[k] = ((gridsize-1)-coords[k][0], (gridsize-1)-coords[k][1])

print(coords[2026])
# 11:47pm...