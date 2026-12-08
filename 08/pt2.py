# 8:32am
filename = "input.txt"
# filename = "example.txt"

password, index, length = "", "", ""
with open(filename, "r") as f:
	line = f.readline().strip()
	password = line.split(" ")[1]
	line = f.readline().strip()
	index = int(line.split(" ")[2])
	line = f.readline().strip()
	length = int(line.split(" ")[2])
	line = f.readline().strip()

seed = password
index += 100000000000000 - len(seed)
for n in range(len(seed)+1):
	password = password + password[n-1:(n-1)+n][::-1]

def gauss(n):
	# sum of numbers up to N
	# = length of password after N rounds
	return int((n*(n+1))/2)

def needed_rounds(n):
	r = 0
	search_window = 1000000
	while gauss(r) < n:
		if (gauss(r+search_window) < n) or search_window==1:
			r+=search_window
		else:
			while (gauss(r+search_window) >= n) and search_window>1:
				search_window = search_window // 2
	# print(r, gauss(r), search_window)
	return r

def predict_letter(n):
	# get what round created that letter
	round = needed_rounds(n)
	if round <= len(seed):
		# print("solvable")
		return n, password[n+len(seed)-1]
	# calculate exact letter index from previous round
	round_start_index = gauss(round-1)
	offset = n - round_start_index
	choice_index = (round+round) - offset
	# print("{} derived in round {} at ind {}".format(n, round, choice_index))
	return predict_letter(choice_index-len(seed))

decoded = ""
for n in range(index,index+length):
	decoded+= predict_letter(n)[1]
print(decoded)