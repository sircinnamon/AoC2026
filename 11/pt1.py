# 8:33am
import re
filename = "input.txt"
# filename = "example.txt"

acc = 2026
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		match = re.match(r"acc = (-?\d+|acc) ([+-]) (-?\d+|acc)", line)
		cond_match = re.match(r".*if acc ([<>]) (-?\d+)", line)
		# print("acc = {} {} {}".format(match.group(1), match.group(2), match.group(3)))
		# if cond_match:
		# 	print("\tif acc {} {}".format(cond_match.group(1), cond_match.group(2)))
		v1 = int(match.group(1)) if match.group(1) != "acc" else acc
		v2 = int(match.group(3)) if match.group(3) != "acc" else acc
		if match.group(2) == "-": v2 = v2 * -1
		if cond_match:
			if cond_match.group(1) == ">" and acc > int(cond_match.group(2)):
				acc = v1 + v2
			if cond_match.group(1) == "<" and acc < int(cond_match.group(2)):
				acc = v1 + v2
		else:
			acc = v1 + v2

		line = f.readline().strip()
print(acc)