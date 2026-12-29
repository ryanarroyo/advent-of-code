instructions = {}

with open("input.txt") as file:
    for line in file:
        parts = line.strip().split()
        name = parts[0]

        if parts[2] == "at":
            x, y = map(int, parts[3].split(","))
            instructions[name] = ("at", x, y)

        elif parts[2] == "between":
            instructions[name] = ("between", parts[3], parts[5])

        else:
            dx, dy = map(int, parts[2].split(","))
            instructions[name] = ("from", dx, dy, parts[4])

print("Total instructions:", len(instructions))
print("SHOVEL:", instructions["SHOVEL"])

from functools import cache

@cache
def resolve(name):
    instruction = instructions[name]

    if instruction[0] == "at":
        return instruction[1], instruction[2]

    elif instruction[0] == "from":
        dx, dy, reference = instruction[1:]
        x, y = resolve(reference)
        return x + dx, y + dy

    elif instruction[0] == "between":
        first, second = instruction[1:]

        x1, y1 = resolve(first)
        x2, y2 = resolve(second)

        return (x1 + x2) // 2, (y1 + y2) // 2


x, y = resolve("SHOVEL")
print(f"Answer: {x},{y}")
print(resolve.cache_info())