# 8:50am
import re
filename = "input.txt"
# filename = "example.txt"

instructions = {}
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		if match := re.match(r"([A-Z]+) is at (\d+),(\d+)", line):
			instructions[match.group(1)] = ("exact", int(match.group(2)), int(match.group(3)))
		if match := re.match(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", line):
			instructions[match.group(1)] = ("offset", int(match.group(2)), int(match.group(3)), match.group(4))
		if match := re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
			instructions[match.group(1)] = ("between", match.group(2), match.group(3))
		line = f.readline().strip()

def get_location(key):
	i = instructions[key]
	if i[0] == "exact":
		return (i[1], i[2])
	if i[0] == "offset":
		ref = get_location(i[3])
		coord = (ref[0]+i[1], ref[1]+i[2])
		instructions[key] = ("exact", coord[0], coord[1])
		return coord
	if i[0] == "between":
		ref_a = get_location(i[1])
		ref_b = get_location(i[2])
		coord = (ref_a[0]+((ref_b[0] - ref_a[0])//2), ref_a[1]+((ref_b[1] - ref_a[1])//2))
		instructions[key] = ("exact", coord[0], coord[1])
		return coord
# print(instructions)
print(get_location("SHOVEL"))