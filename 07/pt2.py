# 9:03am
import re
filename = "input.txt"
# filename = "example.txt"

instructions = {}
locations = {}
def formatBetween(instr):
	# ensure a between instr is alphebetical
	# because both arrangements have the same meaning
	# for alias detection
	if instr[0] == "between" and instr[1] > instr[2]:
		return (instr[0], instr[2], instr[1])
	return instr

with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		if match := re.match(r"([A-Z]+) is at (\d+),(\d+)", line):
			# if(match.group(1) not in instructions):
				# instructions[match.group(1)] = []
			# instructions[match.group(1)].append(("exact", int(match.group(2)), int(match.group(3))))
			locations[match.group(1)] = (int(match.group(2)), int(match.group(3)))
		if match := re.match(r"([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)", line):
			if(match.group(1) not in instructions):
				instructions[match.group(1)] = []
			if(match.group(4) not in instructions):
				instructions[match.group(4)] = []
			instructions[match.group(1)].append(("offset", int(match.group(2)), int(match.group(3)), match.group(4)))
			instructions[match.group(4)].append(("offset", int(match.group(2))*-1, int(match.group(3))*-1, match.group(1)))
		if match := re.match(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)", line):
			if(match.group(1) not in instructions):
				instructions[match.group(1)] = []
			if(match.group(2) not in instructions):
				instructions[match.group(2)] = []
			if(match.group(3) not in instructions):
				instructions[match.group(3)] = []
			instructions[match.group(1)].append(formatBetween(("between", match.group(2), match.group(3))))
			instructions[match.group(1)].append(formatBetween(("between", match.group(3), match.group(2))))
			instructions[match.group(2)].append(("along", match.group(1), match.group(3)))
			instructions[match.group(3)].append(("along", match.group(1), match.group(2)))
		line = f.readline().strip()

located_alias = True
while located_alias:
	located_alias = False
	keys = list(instructions.keys())
	for i in range(len(keys)):
		k1 = keys[i]
		for k2 in keys[i+1:]:
			if not set(instructions[k1]).isdisjoint(set(instructions[k2])):
				located_alias = True
				instructions[k1] = list(set(instructions[k1] + instructions[k2]))
				instructions[k2] = []
				for instr in instructions:
					for j, clue in enumerate(instructions[instr]):
						if clue[0] == "offset" and clue[3] == k2:
							instructions[instr][j] = (clue[0], clue[1], clue[2], k1)
						if clue[0] == "between" and clue[1] == k2:
							instructions[instr][j] = formatBetween((clue[0], k1, clue[2]))
						if clue[0] == "between" and clue[2] == k2:
							instructions[instr][j] = formatBetween((clue[0], clue[1], k1))
						if clue[0] == "along" and clue[1] == k2:
							instructions[instr][j] = (clue[0], k1, clue[2])
						if clue[0] == "along" and clue[2] == k2:
							instructions[instr][j] = (clue[0], clue[1], k1)
				if k2 in locations:
					locations[k1] = locations[k2]
					del locations[k2]

for k in list(instructions.keys()):
	if len(instructions[k]) == 0:
		del instructions[k]
	else:
		instructions[k] = list(set(instructions[k]))

def get_location(key, instruction):
	if key in locations: return locations[key]
	i = instruction
	if i[0] == "offset":
		ref = locations[i[3]]
		if ref == None: return None
		coord = (ref[0]+i[1], ref[1]+i[2])
		locations[key] = (coord[0], coord[1])
		return coord
	if i[0] == "between":
		ref_a = locations[i[1]]
		ref_b = locations[i[2]]
		if ref_a == None or ref_b == None: return None
		coord = (ref_a[0]+((ref_b[0] - ref_a[0])//2), ref_a[1]+((ref_b[1] - ref_a[1])//2))
		locations[key] = (coord[0], coord[1])
	if i[0] == "along":
		ref_a = locations[i[1]]
		ref_b = locations[i[2]]
		if ref_a == None or ref_b == None: return None
		coord = (ref_a[0]+((ref_b[0] - ref_a[0]) * -1), ref_a[1]+((ref_b[1] - ref_a[1]) *-1))
		locations[key] = (coord[0], coord[1])
		return coord

def is_solvable(key):
	if key in locations: return True # already solved
	for i in instructions[key]:
		if i[0] == "offset":
			if i[3] in locations: return i
		if i[0] == "between":
			if i[1] in locations and i[2] in locations: return i
		if i[0] == "along":
			if i[1] in locations and i[2] in locations: return i
	return False

round = 0
while not is_solvable("X"):
	check_keys = filter(lambda x: x not in locations, instructions.keys())
	solved_any = 0
	for k in check_keys:
		solvable = is_solvable(k)
		if solvable:
			get_location(k, solvable)
			solved_any +=1
			# print("Solved {}".format(k))
	print("Round {} solved {}".format(round, solved_any))
	round+=1
	if not solved_any:
		break
# print(instructions)
print("{} of {} keys solved".format(len(locations.keys()), len(instructions.keys())))
# print(get_location("X", is_solvable("X")))
def keyinfo(key, level=0):
	print("\t"*level + "{} {} {}".format(key, locations[key] if key in locations else "?", instructions[key]))

def dependency_tree(key, depset):
	deps = set()
	for i in instructions[key]:
		if i[0] == "offset":
			deps.add(i[3])
		if i[0] == "between" or i[0] == "along":
			deps.add(i[1])
			deps.add(i[2])
	for d in deps:
		if d not in depset:
			depset.add(d)
			depset.union(dependency_tree(d, depset))
	return depset
keyinfo("X")
print(is_solvable("X"))
deps = dependency_tree("X", set())
# print(deps)
print("{} total deps".format(len(deps)))
print("{} located deps".format(len(list(filter(lambda x: x in locations, deps)))))
# for k in instructions:
# 	if k not in locations and len(instructions[k]) >=3:
# 		print(k, instructions[k])	
keyinfo("X")
keyinfo("BR", 1)
keyinfo("N", 2)
keyinfo("QHVWF", 3)
keyinfo("KD", 2)
keyinfo("HMVF", 3)
keyinfo("TKRRD", 1)
print("=====")
keyinfo("MVRG", 0)
keyinfo("BWQR", 1)
keyinfo("RVJ", 2)
keyinfo("DWHP", 2)
keyinfo("SGJHJQ", 2)

# print(list(filter(lambda x: x in locations, deps)))

# keyinfo("KVQ")
# print(get_location("X",is_solvable("X")))
