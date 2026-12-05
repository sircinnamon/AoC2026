# 9:07am
import re
filename = "input.txt"
# filename = "example.txt"

buttons = list()
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		line = re.sub(r'[\[\]]', "", line)
		buttons = line.split(" ")
		line = f.readline().strip()
# print(buttons)

def pressButton(curr, button):
	# A, *A, /A, A->B, oct, bksp
	if len(curr) == 0: curr = "0"
	if re.match(r"^\d+$", button):
		out = curr+button
		if(out[0] == "0"): out = out[1:]
		return out
	if match := re.match(r"^\*(\d+)$", button):
		return str(int(curr) * int(match.group(1)))
	if match := re.match(r"^\/(\d+)$", button):
		return str(int(curr) // int(match.group(1)))
	if match := re.match(r"^(\d+)->(\d+)$", button):
		return curr.replace(match.group(1), match.group(2))
	if button == "oct":
		return oct(int(curr)).replace("0o", "")
	if button == "bksp":
		return (curr[:-1] or "0")

outputs = set(["0"])
new_numbers = list(["0"])
while len(new_numbers):
	curr = new_numbers.pop()
	for b in buttons:
		newout = pressButton(curr, b)
		if len(newout) > 4: continue
		if newout not in outputs:
			new_numbers.append(newout)
			outputs.add(newout)
# print(outputs)
print(sum(map(int, outputs)))