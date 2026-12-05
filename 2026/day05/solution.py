def parse(data: str):
    buttons = data.split(" ")
    elements = [element.strip("[]") for element in buttons]
    return elements


def get_instruction(button: str, current_value: int) -> int:
    if button.startswith("*"):
        return current_value * int(button[1:])

    if button.startswith("/"):
        return current_value // int(button[1:])

    if "->" in button:
        a, b = button.split("->")

        return int(str(current_value).replace(a, b))

    if button == "oct":
        return int(oct(current_value)[2:])

    if button == "bksp":
        return int(str(current_value)[:-1] or "0")

    else:
        return int(str(current_value) + button)

def get_new_instruction(button: str, current_value: int) -> int:
    if button.startswith("*"):
        result = current_value * int(button[1:])

    elif button.startswith("/"):
        result = current_value // int(button[1:])

    elif "->" in button:
        a, b = button.split("->")
        result = int(str(current_value).replace(a, b))

    elif button == "oct":
        result = int(oct(current_value)[2:])

    elif button == "bksp":
        result = int(str(current_value)[:-1] or "0")

    else:
        result = int(str(current_value) + button)

    return current_value if result > 9999 else result

def bfs2(buttons: list[str]):
    queue = [0]
    results = set([0])

    while queue:

        current_value = queue.pop(0)

        for button in buttons:
            new_value = get_new_instruction(button, current_value)

            if new_value not in results:
                results.add(new_value)
                queue.append(new_value)

    return results


        
def bfs(buttons: list[str]):
    queue = [(0, 0)]
    results = set()

    while queue:

        current_value, depth = queue.pop(0)
        results.add(current_value)

        if depth == 3:
            continue

        for button in buttons:
            new_value = get_instruction(button, current_value)
            queue.append((new_value, depth + 1))

    return results


def part1(data: str):
    elements = parse(data)

    return sum(bfs(elements))


def part2(data: str):
    elements = parse(data)

    return sum(bfs2(elements))
