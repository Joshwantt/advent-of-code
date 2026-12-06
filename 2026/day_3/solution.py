class TreeRow:
    def __init__(self, row: int) -> None:
        self.row_index: int = row
        self.tree_positions: list[int] = []
        self.tree_lookup: set[int] = set()

    def add_tree(self, col: int) -> None:
        self.tree_positions.append(col)
        self.tree_lookup.add(col)

class TreeMap:
    def __init__(self) -> None:
        self.tree_rows: list[TreeRow] = []
        self.width: int = 0

    def add_row(self, tree_row: TreeRow) -> None:
        self.tree_rows.append(tree_row)

    def position_has_tree(self, row: int, col: int) -> bool:
        return col in self.tree_rows[row].tree_lookup

    def count_tree_squares(self) -> int:
        total: int = 0

        for tree_row in self.tree_rows:
            for i, left_col in enumerate(tree_row.tree_positions):
                for right_col in tree_row.tree_positions[i + 1:]:
                    side_length: int = right_col - left_col
                    top_row: int = tree_row.row_index - side_length

                    if top_row < 0: # top row is out of range, and as side_length grows it'll only get more out of bounds
                        break

                    top_is_tree: bool = self.position_has_tree(row=top_row, col=left_col)

                    if not top_is_tree:
                        continue

                    top_right_is_tree: bool = self.position_has_tree(row=top_row, col=right_col)

                    if not top_right_is_tree:
                        continue

                    total += 1

        return total

    def count_rotated_tree_squares(self) -> int:
        total: int = 0
        height: int = len(self.tree_rows)

        for tree_row in self.tree_rows:
            for tree_col in tree_row.tree_positions:
                for side_length in range(1, height):
                    top_row: int = tree_row.row_index - side_length

                    if top_row < 0: # top row is out of range, and as side_length grows it'll only get more out of bounds
                        break

                    for offset in range(side_length):
                        right_col: int = tree_col + offset
                        left_col: int = right_col - side_length

                        if left_col < 0 or right_col >= self.width: # square is out of range
                            continue

                        top_is_tree: bool = self.position_has_tree(row=top_row, col=left_col + offset)

                        if not top_is_tree:
                            continue

                        top_right_is_tree: bool = self.position_has_tree(row=top_row + offset, col=right_col)

                        if not top_right_is_tree:
                            continue

                        bottom_left_is_tree: bool = self.position_has_tree(row=tree_row.row_index - offset, col=left_col)

                        if not bottom_left_is_tree:
                            continue

                        total += 1 # if we make it here its valid

        return total

tree_locations: TreeMap = TreeMap()

with open("input") as file:
    for r_index, line in enumerate(file):

        tree_row = TreeRow(r_index)
        tree_locations.add_row(tree_row) # reference

        if r_index == 0:
            tree_locations.width = len(line.strip())

        for c_index, char in enumerate(line):
            if char == "#":
                tree_row.add_tree(c_index)
            
print(f"Part 1: {tree_locations.count_tree_squares()}")
print(f"Part 2: {tree_locations.count_rotated_tree_squares()}")