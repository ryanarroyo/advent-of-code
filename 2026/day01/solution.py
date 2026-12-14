
# Read the puzzle input
ids = []

with open("input.txt", "r") as file:
    for line in file:
        ids.append(int(line.strip()))

# Count the occurrences of each ID
counts = {}

for id_number in ids:
    counts[id_number] = counts.get(id_number, 0) + 1

# Rank the IDs by frequency
ranked_ids = sorted(counts, key=counts.get, reverse=True)

# Select the three most common IDs
top_three = ranked_ids[:3]

# Multiply them together
answer = 1

for id_number in top_three:
    answer *= id_number

# Display the results
print("Most common IDs:", top_three)
print("Answer:", answer)
