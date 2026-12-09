# 8:25am
filename = "input.txt"
# filename = "example.txt"

grid = []
CONNECTORS = {
	"NE": "L",
	"NS": "|",
	"NW": "J",
	"ES": "F",
	"EW": "-",
	"SW": "7",
}
TIMES = {
	"|": 2,
	"-": 3,
	"F": 5,
	"7": 7,
	"L": 11,
	"J": 13
}
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		grid.append(list(line))
		line = f.readline().strip()

def print_grid(grid):
	for l in grid: print("".join(l))

def grid_get(grid, coord):
	if coord[0] < 0 or coord[0] >= len(grid[0]): return "#"
	if coord[1] < 0 or coord[1] >= len(grid): return "#"
	return grid[coord[1]][coord[0]]

def collect_neighbors(grid, coord):
	out = []
	# N-E-S-W
	# Possible relations: connected (1), blocked (-1), unknown (0)
	n = grid_get(grid, (coord[0], coord[1]-1))
	e = grid_get(grid, (coord[0]+1, coord[1]))
	s = grid_get(grid, (coord[0], coord[1]+1))
	w = grid_get(grid, (coord[0]-1, coord[1]))
	# print(coord, (n,e,s,w))
	if n == ".": out.append(0) # unknown
	elif n in ["|", "F", "7"]: out.append(1) # connected
	else: out.append(-1) # blocked
	if e == ".": out.append(0) # unknown
	elif e in ["-", "7", "J"]: out.append(1) # connected
	else: out.append(-1) # blocked
	if s == ".": out.append(0) # unknown
	elif s in ["|", "J", "L"]: out.append(1) # connected
	else: out.append(-1) # blocked
	if w == ".": out.append(0) # unknown
	elif w in ["-", "F", "L"]: out.append(1) # connected
	else: out.append(-1) # blocked

	return out

def solve_connections(conns):
	# N E S W
	dirs = "NESW"
	if conns.count(-1) == 2:
		# 2 blocked directions, must connect the other two
		inds = [i for i, c in enumerate(conns) if c != -1]
		return CONNECTORS[dirs[inds[0]]+dirs[inds[1]]]
	if conns.count(1) == 2:
		# 2 connected directions, must connect the other two
		inds = [i for i, c in enumerate(conns) if c == 1]
		return CONNECTORS[dirs[inds[0]]+dirs[inds[1]]]
	return "."

# print_grid(grid)
# print(collect_neighbors(grid, (0,0)))
# print(collect_neighbors(grid, (1,0)))
# print(collect_neighbors(grid, (2,0)))
# quit()
# get print time of all starting traces
printtime = 0
for y in range(len(grid)):
	for x in range(len(grid[y])):
		trace = grid[y][x]
		if trace != "." and trace != "#":
			printtime += TIMES[trace] * (1 + y + (1000*x))
# solve for missing
y = 0
while y < len(grid):
	x = 0
	while x < len(grid[y]):
		coord = (x,y)
		trace = grid_get(grid, coord)
		if trace != ".": x+=1; continue
		neighbors = collect_neighbors(grid, coord)
		newtrace = solve_connections(neighbors)
		if newtrace != ".":
			grid[y][x] = newtrace
			# print("Solved {}: {}".format(coord, newtrace))
			printtime += TIMES[newtrace] * (1 + y + (1000*x))
			y = y-1
			x = x-1
		x += 1
	y += 1
# print_grid(grid)
print(printtime)