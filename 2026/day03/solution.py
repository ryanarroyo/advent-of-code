# Read the puzzle input
grid = []

with open("input.txt") as f:
    for line in f:
        grid.append(line.strip())

# Determine the dimensions
height = len(grid)
width = len(grid[0])

# Initialize the square counter
count = 0

# Visit every position in the forest
for row in range(height):
    for col in range(width):

        # Check for a top-left tree
        if grid[row][col] == "#":

            # Calculate the largest possible square
            max_size = min(height - row - 1, width - col - 1)

            # Test every possible square size
            for size in range(1, max_size + 1):

                # Check the remaining three corners
                if (
                    grid[row][col + size] == "#"
                    and grid[row + size][col] == "#"
                    and grid[row + size][col + size] == "#"
                ):
                    count += 1

print(count)