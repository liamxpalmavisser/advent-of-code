def parse(data: str):
    return list(map(int, data.splitlines()))


def part1(data: str):
    counts = {}
    nums = parse(data)

    for num in nums:
        counts[num] = counts.get(num, 0) + 1

    top = []

    for num, count in counts.items():
        top.append((num, count))
        top.sort(key=lambda x: x[1], reverse=True)

        if len(top) > 3:
            top.pop()

    return top[0][0] * top[1][0] * top[2][0]


def part2(data: str):
    counts = {}
    nums = parse(data)

    for num in nums:
        counts[num] = counts.get(num, 0) + 1

    top = []

    for num, count in counts.items():
        top.append((num, count))
        top.sort(key=lambda x: x[1], reverse=False)

        if len(top) > 3:
            top.pop()

    return top[0][0] * top[1][0] * top[2][0]
