from enum import Enum

class Waypoint(Enum):
    Red = "r"
    Orange = "o"
    Yellow = "y"
    Green = "g"
    Blue = "b"
    Violet = "v"


class StateMachine:
    def __init__(self, table: dict[tuple[Waypoint, Waypoint], tuple[Waypoint, int]], start: Waypoint) -> None:
        self.table = table
        self.state: Waypoint = start
        self.total: int = 0

    def transition(self, symbol: Waypoint) -> int:
        self.state, output = self.table[(self.state, symbol)]
        self.total += output
        return output

# this was painful
table: dict[tuple[Waypoint, Waypoint], tuple[Waypoint, int]] = {
    (Waypoint.Red, Waypoint.Red): (Waypoint.Red, 6),
    (Waypoint.Red, Waypoint.Orange): (Waypoint.Orange, 1),
    (Waypoint.Red, Waypoint.Yellow): (Waypoint.Yellow, 2),
    (Waypoint.Red, Waypoint.Green): (Waypoint.Green, 3),
    (Waypoint.Red, Waypoint.Blue): (Waypoint.Blue, 4),
    (Waypoint.Red, Waypoint.Violet): (Waypoint.Violet, 5),
    (Waypoint.Orange, Waypoint.Red): (Waypoint.Red, 5),
    (Waypoint.Orange, Waypoint.Orange): (Waypoint.Orange, 6),
    (Waypoint.Orange, Waypoint.Yellow): (Waypoint.Yellow, 1),
    (Waypoint.Orange, Waypoint.Green): (Waypoint.Green, 2),
    (Waypoint.Orange, Waypoint.Blue): (Waypoint.Blue, 3),
    (Waypoint.Orange, Waypoint.Violet): (Waypoint.Violet, 4),
    (Waypoint.Yellow, Waypoint.Red): (Waypoint.Red, 4),
    (Waypoint.Yellow, Waypoint.Orange): (Waypoint.Orange, 5),
    (Waypoint.Yellow, Waypoint.Yellow): (Waypoint.Yellow, 6),
    (Waypoint.Yellow, Waypoint.Green): (Waypoint.Green, 1),
    (Waypoint.Yellow, Waypoint.Blue): (Waypoint.Blue, 2),
    (Waypoint.Yellow, Waypoint.Violet): (Waypoint.Violet, 3),
    (Waypoint.Green, Waypoint.Red): (Waypoint.Red, 3),
    (Waypoint.Green, Waypoint.Orange): (Waypoint.Orange, 4),
    (Waypoint.Green, Waypoint.Yellow): (Waypoint.Yellow, 5),
    (Waypoint.Green, Waypoint.Green): (Waypoint.Green, 6),
    (Waypoint.Green, Waypoint.Blue): (Waypoint.Blue, 1),
    (Waypoint.Green, Waypoint.Violet): (Waypoint.Violet, 2),
    (Waypoint.Blue, Waypoint.Red): (Waypoint.Red, 2),
    (Waypoint.Blue, Waypoint.Orange): (Waypoint.Orange, 3),
    (Waypoint.Blue, Waypoint.Yellow): (Waypoint.Yellow, 4),
    (Waypoint.Blue, Waypoint.Green): (Waypoint.Green, 5),
    (Waypoint.Blue, Waypoint.Blue): (Waypoint.Blue, 6),
    (Waypoint.Blue, Waypoint.Violet): (Waypoint.Violet, 1),
    (Waypoint.Violet, Waypoint.Red): (Waypoint.Red, 1),
    (Waypoint.Violet, Waypoint.Orange): (Waypoint.Orange, 2),
    (Waypoint.Violet, Waypoint.Yellow): (Waypoint.Yellow, 3),
    (Waypoint.Violet, Waypoint.Green): (Waypoint.Green, 4),
    (Waypoint.Violet, Waypoint.Blue): (Waypoint.Blue, 5),
    (Waypoint.Violet, Waypoint.Violet): (Waypoint.Violet, 6),
}

def optimise_route(route: list[Waypoint]) -> list[Waypoint]:

    priority: dict[Waypoint, int] = {
        Waypoint.Red: 0,
        Waypoint.Violet: 0,
        Waypoint.Blue: 0,
        Waypoint.Green: 0,
        Waypoint.Yellow: 0,
        Waypoint.Orange: 0,
    }

    optimised: list[Waypoint] = []

    for waypoint in route:
        priority[waypoint] += 1

    for step, count in priority.items():
        for _ in range(count):
            optimised.append(step)

    return optimised

with open("input") as file:
    for route in file:
        route = route.strip()

        route_sm: StateMachine = StateMachine(table = table, start = Waypoint.Red)
        program_sm: StateMachine = StateMachine(table = table, start = Waypoint.Red)

        program_route: list[Waypoint] = []

        for point in route:
            waypoint: Waypoint = Waypoint(point)
            route_sm.transition(waypoint)
            program_route.append(waypoint) # build this while we're here for part 2

        print(f"Part 1: {route_sm.total}")

        for point in optimise_route(program_route):
            program_sm.transition(point)

        print(f"Part 2: {program_sm.total}")
