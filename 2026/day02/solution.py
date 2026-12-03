WAYPOINTS = "roygbv"


def get_number_steps(program: list[str], waypoints: str) -> int:
    current = program.pop(0)
    steps = 0

    while current is not None:
        steps += 1

        char = waypoints[steps % len(waypoints)]
        if current == char:
            current = program.pop(0) if program else None

    return steps


def part1(data: str) -> int:
    return get_number_steps(list(data), WAYPOINTS)


def part2(data: str):
    sort_dictionary = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}
    program = sorted(data, key=lambda char: sort_dictionary[char])

    steps = get_number_steps(program, WAYPOINTS)

    return steps
