def parse(data: str) -> dict[tuple[int, int], str]:
    return {
        (r, c): char
        for r, line in enumerate(data.splitlines())
        for c, char in enumerate(line)
    }


def get_graph(splitters, height):
    graph = {}

    for r, c in splitters:
        neighbors = []

        for dc in (-1, 1):
            for nr in range(r + 1, height):
                neighbor = (nr, c + dc)

                if neighbor in splitters:
                    neighbors.append(neighbor)
                    break

        graph[r, c] = neighbors

    return graph


def build_manifold(data: str):
    grid = parse(data)
    height = len(data.splitlines())

    r, c = next(pos for pos, char in grid.items() if char == "S")
    splitters = {pos for pos, char in grid.items() if char == "^"}

    first = next(
        ((nr, c) for nr in range(r + 1, height) if (nr, c) in splitters),
        None,
    )

    return get_graph(splitters, height), first


def bfs(graph, start):
    queue = [start]
    visited = {start}

    while queue:
        current = queue.pop(0)

        for neighbor in graph[current]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)

    return visited


def dfs(graph, current, cache):
    if current not in cache:
        neighbors = graph[current]
        exits = 2 - len(neighbors)

        cache[current] = exits + sum(
            dfs(graph, neighbor, cache) for neighbor in neighbors
        )

    return cache[current]


def part1(data: str):
    graph, start = build_manifold(data)

    return len(bfs(graph, start)) if start is not None else 0


def part2(data: str):
    graph, start = build_manifold(data)

    return dfs(graph, start, {}) if start is not None else 1
