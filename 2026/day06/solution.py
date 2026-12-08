def parse(data: str) -> dict[int, list[int]]:
    graph = {}

    for line in data.splitlines():
        raw_node, raw_neighbors = line.split("-")
        node = int(raw_node)
        neighbors = list(map(int, raw_neighbors.split(",")))

        graph.setdefault(node, []).extend(neighbors)

        for neighbor in neighbors:
            graph.setdefault(neighbor, []).append(node)

    return graph


def bfs(graph, start, is_target):
    queue = [(start, 0)]
    visited = {start}

    while queue:
        node, distance = queue.pop(0)

        if is_target(node):
            return distance

        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append((neighbor, distance + 1))
                visited.add(neighbor)


def get_possible_positions(origin, distance):
    x, y = origin

    return {
        (x + dx, y + dy)
        for dx in range(-distance, distance + 1)
        for dy in range(-distance, distance + 1)
        if abs(dx) + abs(dy) == distance
    }


def part1(data: str):
    graph = parse(data)

    def is_corner(node):
        return len(graph[node]) == 2

    return max(graph, key=lambda node: bfs(graph, node, is_corner))


def part2(data: str):
    graph = parse(data)

    anchors = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35),
    }
    target = 2026

    possible_positions = []

    for node, origin in anchors.items():
        distance = bfs(graph, node, lambda node: node == target)
        possible_positions.append(get_possible_positions(origin, distance))

    candidates = set.intersection(*possible_positions)

    ((x, y),) = candidates

    return f"{x},{y}"
