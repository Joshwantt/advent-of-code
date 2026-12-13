class Button:
    def __init__(self, digit_limit: bool = False):
        self.digit_limit = digit_limit

    def press(self, value: int) -> int:
        out: int = self.apply(value=value)

        if self.exceeds_four_digits(value=out):
            return value

        return out

    def apply(self, value: int) -> int:
        raise NotImplementedError

    def exceeds_four_digits(self, value: int) -> bool:
        return self.digit_limit and len(str(value)) > 4


class Multiply(Button):
    def __init__(self, factor: int, digit_limit: bool = False):
        super().__init__(digit_limit=digit_limit)
        self.factor = factor

    def apply(self, value: int) -> int:
        return value * self.factor


class Divide(Button):
    def __init__(self, factor: int, digit_limit: bool = False):
        super().__init__(digit_limit=digit_limit)
        self.factor = factor

    def apply(self, value: int) -> int:
        return value // self.factor


class Replace(Button):
    def __init__(self, old_value: int, new_value: int, digit_limit: bool = False):
        super().__init__(digit_limit=digit_limit)
        self.new_value = new_value
        self.old_value = old_value

    def apply(self, value: int) -> int:
        return int(str(value).replace(str(self.old_value),str(self.new_value)))


class Octal(Button):
    def apply(self, value: int) -> int:
        return int(format(value,"o"))


class Backspace(Button):
    def apply(self, value: int) -> int:
        value_str = str(value)

        if len(value_str) <= 1:
            return 0

        return int(value_str[:-1])


class Append(Button):
    def __init__(self, value: int, digit_limit: bool = False):
        super().__init__(digit_limit=digit_limit)
        self.value = value

    def apply(self, value: int) -> int:
        return int(str(value) + str(self.value))


def button_parser(button: str, digit_limit: bool = False) -> Button:
    instruction: str = button.strip("[]")

    if instruction[0] == "*":
        return Multiply(factor=int(instruction[1:]), digit_limit=digit_limit)

    elif instruction[0] == "/":
        return Divide(factor=int(instruction[1:]), digit_limit=digit_limit)

    elif instruction == "bksp":
        return Backspace(digit_limit=digit_limit)

    elif instruction == "oct":
        return Octal(digit_limit=digit_limit)

    elif instruction.isdigit():
        return Append(value=int(instruction), digit_limit=digit_limit)

    elif "->" in instruction:
        old, new = instruction.split("->")
        return Replace(old_value=int(old), new_value=int(new), digit_limit=digit_limit)

    raise ValueError(f"unknown button: {button}")


## part 1
with open("input") as file:
    for inputs in file:

        buttons: list[Button] = []
        seen: set[int] = {0}
        current: set[int] = {0}

        instructions = inputs.split()

        for button in instructions:
            buttons.append(button_parser(button=button))

        for _ in range(3):
            next_set: set[int] = set()

            for value in current:
                for button in buttons:
                    next_set.add(button.press(value=value))

            current = next_set.difference(seen)
            seen = seen.union(next_set)
            
        print(f"part 1: {sum(seen)}")

## part 2
with open("input") as file:
    for inputs in file:

        buttons: list[Button] = []
        seen: set[int] = {0}
        current: set[int] = {0}

        instructions = inputs.split()

        for button in instructions:
            buttons.append(button_parser(button=button, digit_limit=True))

        while current:
            next_set: set[int] = set()

            for value in current:
                for button in buttons:
                    next_set.add(button.press(value=value))

            current = next_set.difference(seen)
            seen = seen.union(next_set)
            
        print(f"part 2: {sum(seen)}")