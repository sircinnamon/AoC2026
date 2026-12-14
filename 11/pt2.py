# 8:49am
import re
from collections import deque
filename = "input.txt"
# filename = "example.txt"

# acc = 412
rules = deque()
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		match = re.match(r"acc = (-?\d+|acc) ([+-]) (-?\d+|acc)", line)
		cond_match = re.match(r".*if acc ([<>]) (-?\d+)", line)
		rules.append((match, cond_match))
		# print("acc = {} {} {}".format(match.group(1), match.group(2), match.group(3)))
		# if cond_match:
		# 	print("\tif acc {} {}".format(cond_match.group(1), cond_match.group(2)))
		line = f.readline().strip()

desired = [2026]
print(desired)

def apply_inverse(op, v):
	v1 = int(op.group(1)) if op.group(1) != "acc" else v
	v2 = int(op.group(3)) if op.group(3) != "acc" else v
	if op.group(2) == "+":
		# invert the partner
		if op.group(1) == "acc":
			v2 = v2 * -1
		else:
			v1 = v1 * -1
	else:
		# subtraction
		if op.group(3) == "acc":
			v2 = v2 * -1
	# print("\t{} + {}".format(v1, v2))
	return v1 + v2

while len(rules):
	print(len(rules), len(desired))
	r = rules.pop()
	if r[1] == None:
		# If there is no conditional, modify all desired values
		# invert the change that the operation does....
		rule = r[0]
		desired = list(map(lambda d: apply_inverse(rule, d), desired))
	else:
		# we have a conditional
		new_desired = []
		op = r[0]
		condition = r[1]
		def satisfies(x):
			v = int(condition.group(2))
			if condition.group(1) == ">":
				return x > v
			else:
				return x < v
		# print("{} {} {}".format(op.group(1), op.group(2), op.group(3)))
		for d in desired:
			if not satisfies(d):
				# d can pass through uncahnged
				new_desired.append(d)
				# print("Can pass")
			inverted = apply_inverse(op, d)
			if satisfies(inverted):
				# the inverted value satisfies the condition and can be used
				new_desired.append(inverted)
				# print("Can change")
		desired = new_desired

	# print(r)
	# print(desired)
# desired.sort()
print(desired)
print(len(desired))
