# Parse the input
with open("input.txt") as file:
    buttons = [button.strip("[]") for button in file.read().split()]

print(buttons)


# Define the button interpreter
def apply_button(number, button):
    if button.startswith("*"):
        return number * int(button[1:])

    elif button.startswith("/"):
        return number // int(button[1:])

    elif "->" in button:
        old, new = button.split("->")
        return int(str(number).replace(old, new))

    elif button == "oct":
        return int(format(number, "o"))

    elif button == "bksp":
        return number // 10

    elif button.isdigit():
        return int(str(number) + button)

    else:
        raise ValueError(f"Unknown button: {button}")


# BFS
visited = {0}
current = {0}
round_number = 0

while current:
    round_number += 1
    next_round = set()

    for number in current:
        for button in buttons:
            result = apply_button(number, button)

            if result <= 9999 and result not in visited:
                next_round.add(result)

    visited.update(next_round)
    current = next_round

    print(f"Round {round_number}: {len(current)} new numbers")


print("Total unique numbers:", len(visited))
print("Answer:", sum(visited))