# 8:38am
filename = "input.txt"
# filename = "example.txt"

map = list()
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		map.append(line)
		line = f.readline().strip()

def treeAt(x,y):
	# safe get out of bounds
	if x < 0 or x >= len(map[0]): return False
	if y < 0 or y >= len(map): return False
	return map[y][x] == "#"

sq_count = 0
for y in range(len(map)):
	for x in range(len(map[0])):
		if treeAt(x,y):
			for dx in range(x): # Dont want a 90 deg rotated square...
				for dy in range(y+1):
					if treeAt(dx,dy):
						# xy to dxdy is bottom edge
						# print("Edge at {},{} to {},{}".format(x,y,dx,dy))
						slope = (x-dx, y-dy)
						# print("Slope: {}".format(slope))
						tl = (dx+slope[1], dy-slope[0])
						tr = (x+slope[1], y-slope[0])
						# print("Corners at {} and {}".format(tl, tr))
						if treeAt(tl[0], tl[1]) and treeAt(tr[0], tr[1]):
							sq_count += 1
							# print("SQUARE", x, y, slope)

print(sq_count)