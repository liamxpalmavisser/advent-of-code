def generate(data: str, current_char: str, i: int):
    cur_char = current_char[i % len(current_char)]

    if cur_char == data[0]:
        generate(data[1:], current_char, i + 1)

    if data[0] == "?":
        for char in ["r", "o", "y", "g", "b", "v"]:
            generate(data[1:], current_char + char, i + 1)

    if data == "":
        return current_char

    if data[0] != cur_char:
        generate(data[1:], current_char + char, i)

    return -1
