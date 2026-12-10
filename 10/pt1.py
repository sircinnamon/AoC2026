# 8:13am
from collections import deque
filename = "input.txt"
# filename = "example.txt"

def print_grid(grid):
	for l in grid: print("".join(l))

def get_movecount(grid):
	movecount = 0
	for y in range(len(grid)):
		for x in range(len(grid[y])):
			if grid[y][x] == "@":
				movecount += get_robot_movecount(grid, (x,y))
	return movecount

def get_robot_movecount(grid, start):
	# distance to nearest S
	visited = set()
	open_set = deque([start])
	came_from = {}
	g_score = {}
	g_score[start] = 0
	while len(open_set):
		curr = open_set.popleft()
		visited.add(curr)
		if grid[curr[1]][curr[0]] == "S":
			# print(start, g_score[curr])
			return g_score[curr]
		for offset in [(-1,0),(0,1),(1,0),(0,-1)]:
			neighbor = (curr[0]+offset[0],curr[1]+offset[1])
			if grid[neighbor[1]][neighbor[0]] == "#": continue
			gs = g_score[curr] + 1
			if neighbor not in g_score or gs < g_score[neighbor]:
				g_score[neighbor] = gs
				if neighbor not in visited:
					open_set.append(neighbor)

total_movecount = 1
with open(filename, "r") as f:
	line = f.readline()
	grid = []
	while line:
		if line != "\n":
			grid.append(list(line.strip()))
		else:
			total_movecount = total_movecount * get_movecount(grid)
			grid = []
		line = f.readline()
	total_movecount = total_movecount * get_movecount(grid)
print(total_movecount)