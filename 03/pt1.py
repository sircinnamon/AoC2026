# 8:30am
filename = "input.txt"
# filename = "example.txt"

map = list()
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		map.append(line)
		line = f.readline().strip()

sq_count = 0
for y in range(len(map)):
	for x in range(len(map[0])):
		if map[y][x] == "#":
			dx = x-1
			dy = y-1
			while dx >= 0 and dy >= 0:
				if (map[dy][dx] == map[y][dx] == map[dy][x] == "#"):
					sq_count+=1
				dx -= 1
				dy -= 1

print(sq_count)