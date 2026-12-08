DIRS = [(-1, 0), (-1, 1), (0, 1), (1, 1), (1, 0), (1, -1), (0, -1), (-1, -1)]


def parse(data: str):
    grid = {
        (r, c): char
        for r, row in enumerate(data.splitlines())
        for c, char in enumerate(row)
    }
    return grid


def is_accessible(grid, r, c):
    neighbors = 0

    for dr, dc in DIRS:
        if grid.get((r + dr, c + dc)) == "@":
            neighbors += 1

            if neighbors == 4:
                return False

    return True


def get_accessible(grid):
    return [
        (r, c)
        for (r, c), char in grid.items()
        if char == "@" and is_accessible(grid, r, c)
    ]


def part1(data: str):
    grid = parse(data)

    return len(get_accessible(grid))


def part2(data: str):
    grid = parse(data)
    removed = 0

    accessible = get_accessible(grid)

    while accessible:

        for coord in accessible:
            grid[coord] = "."

        removed += len(accessible)

        accessible = get_accessible(grid)

    return removed
