def pattern_fits(barcode: str, pattern_length: int) -> bool:
    pattern: list[str] = list(barcode[:pattern_length])

    for index in range(pattern_length, len(barcode)):
        pattern_index: int = index % pattern_length
        current_code: str = barcode[index]

        if current_code == "?":
            continue

        if pattern[pattern_index] == "?":
            pattern[pattern_index] = current_code
            continue

        if current_code != pattern[pattern_index]:
            return False

    return True

def find_min_pattern_length(barcode: str) -> int:
    for pattern_length in range(1, len(barcode) + 1):
        if pattern_fits(barcode, pattern_length):
            return pattern_length

    return 0 # should only be reached if the barcode is empty?

total: int = 0

with open("input") as file:
    lines: list[str] = file.read().splitlines()

for barcode in lines:
    total += find_min_pattern_length(barcode)

barcode_long: str = "".join(lines)
total_long: int = find_min_pattern_length(barcode_long)

print(f"Part 1: {total}")
print(f"Part 2: {total_long}")
