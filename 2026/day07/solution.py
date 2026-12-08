def parse(data: str):
    equations = []

    for line in data.splitlines():
        node, instruction = line.split(" is ")

        if instruction.startswith("at "):
            row = {node: 1}
            coords = tuple(map(int, instruction[3:].split(",")))

        elif instruction.startswith("between "):
            a, b = instruction[8:].split(" and ")
            row = {node: 2, a: -1, b: -1}
            coords = (0, 0)

        else:
            offset, a = instruction.split(" from ")
            row = {node: 1, a: -1}
            coords = tuple(map(int, offset.split(",")))

        equations.append((row, coords))

    return equations


def row_reduce(equations, target):
    pivots = {}

    for coefficients, (x, y) in equations:
        row = coefficients.copy()

        while row:
            node = min(row, key=lambda n: (n == target, n))
            factor = row[node]

            # Normalize and store a new pivot row
            if node not in pivots:
                pivots[node] = (
                    {n: v / factor for n, v in row.items()},
                    (x / factor, y / factor),
                )
                break

            pivot, (px, py) = pivots[node]

            for n, v in pivot.items():
                row[n] = row.get(n, 0) - factor * v

            row = {n: v for n, v in row.items() if abs(v) > 0}
            x -= factor * px
            y -= factor * py

    return pivots


def solve(data: str, target: str):
    equations = parse(data)
    reduced = row_reduce(equations, target)

    if target not in reduced:
        raise ValueError(f"Cannot resolve {target}")

    _, (x, y) = reduced[target]
    return f"{x:g},{y:g}"


def part1(data: str):
    return solve(data, "SHOVEL")


def part2(data: str):
    return solve(data, "X")
