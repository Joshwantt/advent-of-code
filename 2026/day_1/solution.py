input: list = []
counts: dict[int,int] = {}

def input_to_list(file: str) -> list:
    return str.splitlines(file)

def tuple_product(ids: list[dict[int,int]]) -> int:
    product = 1

    if len(ids) == 0:
        return 0
    
    for tuple in ids:
        if tuple[0] == 0:
            pass

        product *= tuple[0]

    return product

def find_three(id_counts: dict[int,int], largest: bool) -> list[tuple[int,int]]:
    stack: list[tuple[int,int]] = [] # pretend this list is a stack.

    def beats(new: tuple[int,int], lowest: tuple[int,int]) -> bool:
        if largest:
            return new[1] > lowest[1]
        else:
            return new[1] < lowest[1]

    for pair in id_counts.items():
        if len(stack) == 3:
            if not beats(pair, stack[-1]):
                continue
            stack.pop()

        held: list[tuple[int,int]] = []

        # resort the stack.
        while len(stack) > 0 and beats(pair, stack[-1]): 
            held.append(stack.pop())
        stack.append(pair)
        while held:
            stack.append(held.pop())

    return stack

with open("input") as file:
    input = input_to_list(file.read())

for line in input:
    id = int(line)
    counts[id] = counts.get(id, 0) + 1


top_three: list = find_three(counts, largest=True)
bottom_three: list = find_three(counts, largest=False)

print(f"Part 1: {tuple_product(top_three)}")
print(f"Part 2: {tuple_product(bottom_three)}")