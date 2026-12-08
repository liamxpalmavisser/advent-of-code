def parse(data: str) -> tuple[list[tuple[int, int]], list[int]]:
    raw_ranges, raw_ids = data.split("\n\n")

    ranges = [
        (int(low), int(high))
        for low, high in (line.split("-") for line in raw_ranges.splitlines())
    ]
    ids = list(map(int, raw_ids.splitlines()))

    return ranges, ids


def is_fresh(ingredient_id: int, ranges: list[tuple[int, int]]) -> bool:
    return any(low <= ingredient_id <= high for low, high in ranges)


def merge_ranges(ranges: list[tuple[int, int]]) -> list[tuple[int, int]]:
    for i, (a, b) in enumerate(ranges):
        for j in range(i + 1, len(ranges)):
            c, d = ranges[j]

            if a <= d and c <= b:
                merged = (min(a, c), max(b, d))
                remaining = ranges[:i] + ranges[i + 1 : j] + ranges[j + 1 :]

                return merge_ranges(remaining + [merged])

    return ranges


def part1(data: str) -> int:
    ranges, ids = parse(data)

    return sum(is_fresh(ingredient_id, ranges) for ingredient_id in ids)


def part2(data: str) -> int:
    ranges, _ = parse(data)

    return sum(high - low + 1 for low, high in merge_ranges(ranges))
