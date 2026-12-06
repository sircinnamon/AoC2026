# 9:15am
import re
import math
from collections import deque
filename = "input.txt"
filename = "example.txt"

graph = {}
with open(filename, "r") as f:
	line = f.readline().strip()
	while line:
		match = re.match(r"(\d+)-(.*)", line)
		k = int(match.group(1))
		v = list(map(int, match.group(2).split(",")))
		# print(k, list(v))
		if k not in graph:
			graph[k] = []
		graph[k] += v
		for val in v:
			if val not in graph:
				graph[val] = []
			graph[val] += [k]

		line = f.readline().strip()

print(graph)
known_coords = {
	1: (11, 20),
	2: (10, 22),
	3: (12, 20)
}
# known_coords = {
# 	1: (47, 30),
# 	2: (29, 59),
# 	3: (56, 35)
# }
target = 7
# target = 2026
# vertexes = [1,2,3]
vertexes = [target]
# print(known_coords)
dmaps = {}
for v in vertexes:
	visited = set([v])
	unvisited = deque(graph[v])
	dmaps[v] = {v: 0}
	while len(unvisited):
		t = unvisited.popleft()
		if t in visited: continue
		visited.add(t)
		dmaps[v][t] = 999999999 # inf distance
		visited_neighbors = set(graph[t]).intersection(visited)
		if(len(visited_neighbors) > 1):
			a = visited_neighbors.pop()
			b = visited_neighbors.pop()
			peers = set(graph[a]).intersection(set(graph[b]))
			peers.discard(t)
			dmaps[v][t] = dmaps[v][peers.pop()] + math.sqrt(2)
		for n in graph[t]:
			if n in dmaps[v] and (dmaps[v][n]+1) < dmaps[v][t]:
				dmaps[v][t] = dmaps[v][n]+1
			if n not in visited:
				unvisited.append(n)


print(dmaps)

print(known_coords[1], dmaps[target][1])
print(known_coords[2], dmaps[target][2])
print(known_coords[3], dmaps[target][3])

circles = [set(), set(), set()]
def dist(a, b):
	return math.sqrt((a[0]-b[0])**2 + (a[1]-b[1])**2)

print("AAAA", dist((12,22), (11,20)))
for circle in range(3):
	radius = dmaps[target][circle+1]
	center = known_coords[circle+1]
	for xd in range(math.ceil(radius+1)):
		yd = math.ceil(radius) - xd
		# xd/yd form a manhattan distance from center
		if dist(center, (center[0]+xd, center[1]+yd)) == radius:
			circles[circle].add((center[0]+xd, center[1]+yd))
		if dist(center, (center[0]+xd, center[1]-yd)) == radius:
			circles[circle].add((center[0]+xd, center[1]-yd))
		if dist(center, (center[0]-xd, center[1]+yd)) == radius:
			circles[circle].add((center[0]-xd, center[1]+yd))
		if dist(center, (center[0]-xd, center[1]-yd)) == radius:
			circles[circle].add((center[0]-xd, center[1]-yd))

print("0/1", circles[0].intersection(circles[1]))
print("1/2", circles[1].intersection(circles[2]))
print("1/2", circles[2].intersection(circles[0]))
print(circles[0].intersection(circles[1]).intersection(circles[2]))