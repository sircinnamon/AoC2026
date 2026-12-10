# 8:33am
from collections import deque
filename = "input.txt"
filename = "example.txt"

def print_grid(grid):
	for l in grid: print("".join(l))

def get_movecount(grid):
	movecount = []
	for y in range(len(grid)):
		for x in range(len(grid[y])):
			if grid[y][x] == "@":
				movecount += [get_robot_movecount(grid, (x,y))]
			if grid[y][x] == "W":
				movecount += 0
	print(movecount)
	return sum(movecount)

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

def solve_sequence(grid):
	steps = []
	total_distance = get_movecount(grid)
	print_grid(grid)
	while total_distance > 0:
		if (len(steps) > 25): print("BREAK"); break
		best_score = ((-1,0),9999999)
		print("STEP {}".format(len(steps)))
		for move in [(-1,0),(0,1),(1,0),(0,-1)]:
			newgrid = move_grid(grid, move)
			score = get_movecount(newgrid)
			print("\t {} = {}".format(move, score))
			if (score < best_score[1]):
				best_score = (move, score)
		grid = move_grid(grid, best_score[0])
		print_grid(grid)
		total_distance = best_score[1]
		steps += [best_score]
	print(steps)
	return steps

def move_grid(grid, move):
	# move all robots according to move
	moved = set()
	gcopy = [[i for i in row] for row in grid]
	for y in range(len(gcopy)):
		for x in range(len(gcopy[y])):
			if (x,y) in moved: continue
			if gcopy[y][x] == "@":
				if gcopy[y+move[1]][x+move[0]] == ".":
					gcopy[y][x] = "."
					gcopy[y+move[1]][x+move[0]] = "@"
					moved.add((x+move[0], y+move[1]))
				if gcopy[y+move[1]][x+move[0]] == "S":
					gcopy[y][x] = "."
					gcopy[y+move[1]][x+move[0]] = "W"
					moved.add((x+move[0], y+move[1]))
			if gcopy[y][x] == "W":
				# currently on the finish, move off?
				if gcopy[y+move[1]][x+move[0]] == ".":
					gcopy[y][x] = "S"
					gcopy[y+move[1]][x+move[0]] = "@"
					moved.add((x+move[0], y+move[1]))
	return gcopy

min_moves = 1
with open(filename, "r") as f:
	line = f.readline()
	grid = []
	while line:
		if line != "\n":
			grid.append(list(line.strip()))
		else:
			min_moves = min_moves * len(solve_sequence(grid))
			grid = []
		line = f.readline()
	min_moves = min_moves * len(solve_sequence(grid))
print(min_moves)