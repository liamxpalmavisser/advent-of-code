def parse(data: str):
    grid = [x.split() for x in data.splitlines()]
    operators = grid[-1]

    number_grid = [[] for _ in range(len(grid[0]))]

    for r in grid[:-1]:
        for id, c in enumerate(r):
            number_grid[id].append(int(c))

    return number_grid, operators

def transpose_numbers(number_grid: list[list[int]]):
    new_number_grid = [list(map(str, x)) for x in number_grid]

    transposed = [[] for _ in range



def part1(data: str):
    number_grid, operators = parse(data)

    total = 0
    for operator, numbers in zip(operators, number_grid):
        match operator:
            case "*":
                result = 1
                for num in numbers:
                    result *= num
                total += result
            case "+":
                total += sum(numbers)
    return total


def part2(data: str):
    pass
