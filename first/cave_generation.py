import random

WIDTH = 150
HEIGHT = 50
WALL_CHANCE = 0.65
SMOOTHING_ROUNDS = 10

def make_grid(width, height, wall_chance):
    grid = []
    for y in range(height):
        row = []
        for x in range(width):
            border = x == 0 or y == 0 or x == width - 1 or y == height - 1
            row.append(border or random.random() < wall_chance)
        grid.append(row)
    return grid

def count_wall_neighbors(grid, x, y):
    height, width = len(grid), len(grid[0])
    count = 0

    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dx == 0 and dy == 0:
                continue

            nx, ny = x + dx, y + dy
            if not (0 <= nx < width and 0 <= ny < height) or grid[ny][nx]:
                count += 1

    return count

def smooth(grid):
    height, width = len(grid), len(grid[0])
    updated = [row[:] for row in grid]

    for y in range(1, height - 1):
        for x in range(1, width - 1):
            updated[y][x] = count_wall_neighbors(grid, x, y) >= 5

    return updated

def floor_regions(grid):
    """Return all connected regions of floor cells."""
    height, width = len(grid), len(grid[0])
    visited = set()
    regions = []

    for y in range(height):
        for x in range(width):
            if grid[y][x] or (x, y) in visited:
                continue

            region = []
            stack = [(x, y)]
            visited.add((x, y))

            while stack:
                cx, cy = stack.pop()
                region.append((cx, cy))

                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    nx, ny = cx + dx, cy + dy
                    if (
                        0 <= nx < width
                        and 0 <= ny < height
                        and not grid[ny][nx]
                        and (nx, ny) not in visited
                    ):
                        visited.add((nx, ny))
                        stack.append((nx, ny))

            regions.append(region)

    return regions

def keep_largest_cave(grid):
    regions = floor_regions(grid)
    if not regions:
        return grid

    largest = max(regions, key=len)
    cleaned = [row[:] for row in grid]

    # Turn every floor cell outside the largest region into a wall.
    keep = set(largest)
    for y in range(len(grid)):
        for x in range(len(grid[0])):
            if not grid[y][x] and (x, y) not in keep:
                cleaned[y][x] = True

    return cleaned

def print_grid(grid):
    for row in grid:
        print("".join("#" if cell else "." for cell in row))

grid = make_grid(WIDTH, HEIGHT, WALL_CHANCE)

for _ in range(SMOOTHING_ROUNDS):
    grid = smooth(grid)

print_grid(grid)
grid = keep_largest_cave(grid)
print_grid(grid)
