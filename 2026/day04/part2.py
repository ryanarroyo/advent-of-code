 
barcodes = []

with open("input.txt") as f:
    for line in f:
        barcodes.append(line.strip())

total = 0

for barcode in ["".join(barcodes)]:
    for pattern_length in range(1, len(barcode) + 1):
        instructions = {}
        valid = True

        for index, color in enumerate(barcode):
            if color == "?":
                continue

            instruction_index = index % pattern_length

            if instruction_index in instructions and color != instructions[instruction_index]:
                valid = False
                break
            else:
                instructions[instruction_index] = color

        if valid:
            print("Valid pattern length:", pattern_length)
            total += pattern_length
            break

print("Answer:", total)

for barcode in barcodes:
    for color in barcode:
        if color not in "roygbv?":
            print("Unexpected character:", repr(color))   