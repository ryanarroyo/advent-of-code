from collections import Counter

colors = "roygbv"
with open("input.txt", "r") as file:
    program = file.read().strip()

remaining = Counter(program)
current = 0
total_distance = 0

while sum(remaining.values()) > 0:

    best_distance = 0
    best_color = None

    for color in colors:
        if remaining[color] > 0:
            target = colors.index(color)
            distance = target - current

            if distance <= 0:
                distance += 6

            if distance > best_distance:
                best_distance = distance
                best_color = color

    total_distance += best_distance
    current = colors.index(best_color)
    remaining[best_color] -= 1

print(total_distance)