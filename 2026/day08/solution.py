def parse(data: str):
    seed, start, length = [
        line.split(": ")[1] for line in data.splitlines()
    ]
    return seed, int(start), int(length)


def extend(seed: str, minimum_length: int) -> str:
    step = 1

    while len(seed) < minimum_length:
        seed += seed[step - 1 : 2 * step - 1][::-1]
        step += 1

    return seed


def part1(data: str):
    seed, start, length = parse(data)
    start -= 1

    extended = extend(seed, start + length)

    return extended[start : start + length]


def find_step(seed: str, minimum_length: int) -> int:
    step = 1

    while len(seed) + step * (step + 1) // 2 < minimum_length:
        step += 1

    return step


def get_new_index(index: int, step: int, seed_length: int) -> int:
    return seed_length + step * (step + 3) // 2 - index - 2


def get_char(seed: str, index: int) -> str:
    while index >= len(seed):
        offset = index - len(seed)

        step = int((1 + (8 * offset + 1) ** 0.5) / 2)
        block_start = step * (step - 1) // 2

        index = 2 * step - 2 - (offset - block_start)

    return seed[index]


def part2(data: str):
    seed, start, length = parse(data)
    start += 10**14 - 1

    step = find_step(seed, start + length)

    return "".join(
        get_char(seed, get_new_index(index, step, len(seed)))
        for index in range(start, start + length)
    )
