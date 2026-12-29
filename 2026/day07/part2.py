from sympy import Symbol, linsolve

variables = {}
equations_x = []
equations_y = []


# Create or retrieve a mathematical variable

def get_variable(name):
    if name not in variables:
        variables[name] = Symbol(name)

    return variables[name]


# Parse instructions into equations

with open("input.txt") as file:
    for line in file:
        parts = line.strip().split()
        name = get_variable(parts[0])

        # AT instructions
        if parts[2] == "at":
            x, y = map(int, parts[3].split(","))

            equations_x.append(name - x)
            equations_y.append(name - y)

        # BETWEEN instructions
        elif parts[2] == "between":
            a = get_variable(parts[3])
            b = get_variable(parts[5])

            equations_x.append(2 * name - a - b)
            equations_y.append(2 * name - a - b)

        # FROM instructions
        else:
            dx, dy = map(int, parts[2].split(","))
            reference = get_variable(parts[4])

            equations_x.append(name - reference - dx)
            equations_y.append(name - reference - dy)


# Prepare variables for the solver

all_variables = list(variables.values())

print("Total variables:", len(all_variables))
print("Equations per dimension:", len(equations_x))


# Solve both dimensions

print("Solving horizontal coordinates...")
solutions_x = linsolve(equations_x, all_variables)

print("Solving vertical coordinates...")
solutions_y = linsolve(equations_y, all_variables)


# Extract the coordinates of X

if not solutions_x or not solutions_y:
    print("No consistent solution found.")

else:
    index = all_variables.index(variables["X"])

    x = next(iter(solutions_x))[index]
    y = next(iter(solutions_y))[index]

    if x.free_symbols or y.free_symbols:
        print("X is still dependent on unknown variables.")
        print("Horizontal:", x)
        print("Vertical:", y)

    else:
        print(f"Answer: {x},{y}")