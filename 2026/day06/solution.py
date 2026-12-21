from collections import defaultdict, deque

# 1. Define our BFS function
def bfs(start):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor in graph[current]:
            if neighbor not in distances:
                distances[neighbor] = distances[current] + 1
                queue.append(neighbor)

    return distances


# 2. Parse the input and build our graph
graph = defaultdict(set)

with open("input.txt") as file:
    for line in file:
        light, neighbors = line.strip().split("-")
        light = int(light)

        for neighbor in neighbors.split(","):
            neighbor = int(neighbor)

            graph[light].add(neighbor)
            graph[neighbor].add(light)


# 3. Identify the corners
corners = []

for light, neighbors in graph.items():
    if len(neighbors) == 2:
        corners.append(light)

print("Total lights:", len(graph))
print("Corners:", corners)


# 4. Calculate distances from all four corners
corner_distances = []

for corner in corners:
    corner_distances.append(bfs(corner))


# 5. Find the light equidistant from all four corners
for light in graph:
    distances = []

    for corner_distance in corner_distances:
        distances.append(corner_distance[light])

    if len(set(distances)) == 1:
        print("Answer:", light)