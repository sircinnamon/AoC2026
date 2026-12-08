# 8:19am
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

n = 1
while len(password) < (index + length):
	password = password + password[n-1:(n-1)+n][::-1]
	n+=1
print(password[index-1:index-1+length])