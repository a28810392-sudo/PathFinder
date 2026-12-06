from collections import deque
import heapq


def get_neighbors(node, grid):
    row, col = node
    neighbors = []

    for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        r, c = row + dr, col + dc

        if 0 <= r < len(grid) and 0 <= c < len(grid[0]):
            if grid[r][c] != 0:
                neighbors.append((r, c))

    return neighbors


def build_path(parent, start, end):
    if end not in parent:
        return []

    path = [end]

    while path[-1] != start:
        path.append(parent[path[-1]])

    return path[::-1]


def bfs(grid, start, end):
    queue = deque([start])
    parent = {start: None}
    visited = []

    while queue:
        node = queue.popleft()
        visited.append(node)

        if node == end:
            break

        for neighbor in get_neighbors(node, grid):
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)

    return visited, build_path(parent, start, end)


def dfs(grid, start, end):
    stack = [start]
    parent = {start: None}
    visited = []

    while stack:
        node = stack.pop()
        visited.append(node)

        if node == end:
            break

        for neighbor in reversed(get_neighbors(node, grid)):
            if neighbor not in parent:
                parent[neighbor] = node
                stack.append(neighbor)

    return visited, build_path(parent, start, end)


def heuristic(node, end):
    return abs(node[0] - end[0]) + abs(node[1] - end[1])


def weighted_search(grid, start, end, use_astar=False):
    queue = [(0, start)]
    distance = {start: 0}
    parent = {start: None}
    visited = []
    closed = set()

    while queue:
        priority, node = heapq.heappop(queue)

        if node in closed:
            continue

        closed.add(node)
        visited.append(node)

        if node == end:
            break

        for neighbor in get_neighbors(node, grid):
            r, c = neighbor
            cost = distance[node] + grid[r][c]

            if cost < distance.get(neighbor, float("inf")):
                distance[neighbor] = cost
                parent[neighbor] = node

                priority = cost

                if use_astar:
                    priority += heuristic(neighbor, end)

                heapq.heappush(queue, (priority, neighbor))

    return visited, build_path(parent, start, end)


def dijkstra(grid, start, end):
    return weighted_search(grid, start, end)


def astar(grid, start, end):
    return weighted_search(grid, start, end, True)
