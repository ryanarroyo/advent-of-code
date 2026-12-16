# Read the puzzle input
grid = []

with open("input.txt") as f:
    for line in f:
        grid.append(line.strip())

# Determine the dimensions
height = len(grid)
width = len(grid[0])

# Collect tree coordinates
trees = []

for row in range(height):
    for col in range(width):
        if grid[row][col] == "#":
            trees.append((row, col))

# Create a set for fast membership checks
tree_set = set(trees)

count = 0

# Examine every pair of trees
for tree_a in trees:
    for tree_b in trees:
        if tree_a != tree_b:

            # Unpack the coordinates
            row_a, col_a = tree_a
            row_b, col_b = tree_b

            # Calculate movement from A to B
            dr = row_b - row_a
            dc = col_b - col_a

            # Rotate the movement 90 degrees
            rotated_dr = dc
            rotated_dc = -dr

            # Calculate the remaining corners
            tree_c = (row_b + rotated_dr, col_b + rotated_dc)
            tree_d = (row_a + rotated_dr, col_a + rotated_dc)

            # Verify the square
            if tree_c in tree_set and tree_d in tree_set:
                count += 1

# Correct for duplicates
answer = count // 4

print(answer)