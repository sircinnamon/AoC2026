# 1:55pm
filename = "input.txt"
# filename = "example.txt"

count = 0
def min_i(barcode, count=1):
	iset = list(barcode[0:count])
	if valid_iset(barcode, iset):
		# print(barcode, iset)
		return count
	else:
		return min_i(barcode, count+1)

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

with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		count += min_i(line)
		line = f.readline().strip()

print(count)
