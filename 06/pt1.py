# 8:12am
import re
filename = "input.txt"
# filename = "example.txt"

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

# print(graph)

def remove_border(graph):
	corners = set()
	edges = set()
	inside_graph = {}
	for k in graph:
		if len(graph[k]) == 2: corners.add(k)
		elif len(graph[k]) == 3: edges.add(k)
		else:
			inside_graph[k] = graph[k]
	# print(corners)
	# print(edges)
	for k in inside_graph:
		inside_graph[k] = list(filter(lambda x: x not in corners and x not in edges, inside_graph[k]))
	# print(inside_graph)
	return inside_graph

while len(graph) > 1:
	graph = remove_border(graph)

print(list(graph.keys())[0])