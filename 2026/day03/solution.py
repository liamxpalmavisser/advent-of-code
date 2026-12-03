def parse(data: str) -> dict[tuple[int, int], str]:
    grid = {
        (r, c): char
        for r, row in enumerate(data.splitlines())
        for c, char in enumerate(row)
    }

    return grid


def part1(data: str):
    grid = parse(data)
    size = len(data.splitlines())
    num_squares = 0

    for (r, c), char in grid.items():
        if char != "#":
            continue

        for d in range(1, size - max(r, c)):
            corners = [(r, c + d), (r + d, c), (r + d, c + d)]

            if all(grid[pos] == "#" for pos in corners):
                num_squares += 1

    return num_squares


def part2(data: str):
    pass
