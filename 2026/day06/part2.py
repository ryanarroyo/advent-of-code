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


# 4. Determine the orientation of each corner
for corner in corners:
    distances = bfs(corner)

    change = distances[2] - distances[1]

    print("Corner:", corner, "Change:", change)

# 5. Calculate distances from our two bottom corners
bottom_left = bfs(751)
bottom_right = bfs(1323)


# 6. Calculate relative coordinates
def coordinates(light):
    d_left = bottom_left[light]
    d_right = bottom_right[light]

    y = (d_left + d_right - 40) // 2
    x = d_left - y

    return x, y


print("Light 1:", coordinates(1))
print("Light 2:", coordinates(2))
print("Light 3:", coordinates(3))
print("Light 2026:", coordinates(2026))

# 7. Calculate the offset using light 1
x, y = coordinates(1)

offset_x = 47 - x
offset_y = 30 - y

# 8. Apply the offset to our target light
x, y = coordinates(2026)

print(f"Answer: {x + offset_x},{y + offset_y}")