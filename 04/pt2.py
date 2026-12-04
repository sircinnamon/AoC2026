# 2:10pm
filename = "input.txt"
# filename = "example2.txt"

def min_i(barcode, count=1):
	iset = list(barcode[0:count])
	if valid_iset(barcode, iset):
		# print(barcode, iset)
		return count
	else:
		return False

def valid_iset(barcode, iset):
	if(len(barcode) == len(iset)): return True
	for i in range(len(barcode)):
		instr = iset[i % len(iset)]
		if barcode[i] == "?": continue # can be whatever
		if instr == "?":
			# was wildcard but now is pinned to i
			iset[i % len(iset)] = barcode[i]
			continue
		if instr != barcode[i]: return False
	return True

barcode = ""
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		barcode += line
		line = f.readline().strip()

solved = False
min_i_count = 0
while not solved:
	min_i_count += 1
	solved = min_i(barcode, min_i_count)
print(min_i_count)
