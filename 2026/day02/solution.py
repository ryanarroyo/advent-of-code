colors = "roygbv"
with open("input.txt", "r") as file:
    program = file.read().strip()

current = 0
total_distance = 0

for instruction in program:
    target = colors.index(instruction)
    distance = target - current

    if distance <= 0:
        distance = distance + 6

    total_distance += distance
    current = target

print(total_distance)