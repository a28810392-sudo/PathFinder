import time


def measure(algorithm, grid, start, end):
    start_time = time.perf_counter()

    visited, path = algorithm(grid, start, end)

    elapsed = (time.perf_counter() - start_time) * 1000

    cost = sum(grid[r][c] for r, c in path[1:])

    result = {
        "time": round(elapsed, 4),
        "visited": len(visited),
        "length": len(path) - 1 if path else None,
        "cost": cost if path else None
    }

    return visited, path, result
