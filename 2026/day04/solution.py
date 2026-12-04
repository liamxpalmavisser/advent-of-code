def merge_instructions(instructions: str, chunk: str) -> str | None:
    merged = list(instructions)

    for i, (a, b) in enumerate(zip(instructions, chunk)):
        if a == "?":
            merged[i] = b

        elif b != "?" and a != b:
            return None

    return "".join(merged)


def min_instructions(barcode: str) -> int:
    for size in range(1, len(barcode) + 1):
        chunks = [barcode[i : i + size] for i in range(0, len(barcode), size)]
        instructions = chunks[0]

        for chunk in chunks[1:]:
            merged = merge_instructions(instructions, chunk)

            if merged is None:
                break

            instructions = merged

        else:
            return size


def part1(data: str) -> int:
    barcodes = data.splitlines()
    return sum(min_instructions(barcode) for barcode in barcodes)


def part2(data: str) -> int:
    barcode = "".join(data.splitlines())
    return min_instructions(barcode)
