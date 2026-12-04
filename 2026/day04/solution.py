def parse_1(data: str):
    barcodes = data.splitlines()
    return barcodes


def parse_2(data: str):
    return data.replace("\n", "")


def check_equal(long_string: str, short_string: str):
    instruction = list(long_string)

    for index, (char1, char2) in enumerate(zip(long_string, short_string)):
        if char1 == "?":
            instruction[index] = char2

        elif char2 != "?" and char1 != char2:
            return None

    return "".join(instruction)


def generate(barcode: str):
    for size in range(1, len(barcode) + 1):
        pieces = [barcode[i : i + size] for i in range(0, len(barcode), size)]

        instruction = pieces[0]

        for piece in pieces[1:]:
            result = check_equal(instruction, piece)

            if result is None:
                break

            instruction = result

        else:
            return size


def part1(data: str):
    barcodes = parse_1(data)

    joe = sum([generate(barcode) for barcode in barcodes])

    return joe


def part2(data: str):
    barcode = parse_2(data)
    return generate(barcode)
