import random
import arcade
import timeit
import math
from collections import deque

# Sprite scaling. Make this larger, like 0.5 to zoom in and add
# 'mystery' to what you can see. Make it smaller, like 0.1 to see
# more of the map.
SPRITE_SCALING = 1
SPRITE_SIZE = 10 * SPRITE_SCALING

# How big the grid is
GRID_WIDTH = 150
GRID_HEIGHT = 200
# map 
MAP_WIDTH = 150
MAP_HEIGHT = 400

two_last_row = (MAP_HEIGHT - 1, MAP_HEIGHT - 2)
midle_calc = MAP_WIDTH / 2
entrences = [midle_calc, midle_calc - 1]
max_x = int(MAP_WIDTH * SPRITE_SIZE)
max_y = int(MAP_HEIGHT * SPRITE_SIZE)

# Parameters for cellular automata
CHANCE_TO_START_ALIVE = 0.5
DEATH_LIMIT = 2
BIRTH_LIMIT = 4
NUMBER_OF_STEPS = 10

CHANCE_TO_START_ALIVE_cave = 0.5
DEATH_LIMIT_cave = 4
BIRTH_LIMIT_cave = 4
NUMBER_OF_STEPS_cave = 10


# How big the window is
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

# How fast the camera pans to the player. 1.0 is instant.
CAMERA_SPEED = 0.1
# How close the player can get to the edge before we scroll.
VIEWPORT_MARGIN = 300
CAMERA_ZOOM = 0.25

# player 
MINE_DISTANCE = 50

def merge_grids(grid1, grid2):
    """ Merge two grids by adding corresponding elements. """
    if len(grid1) != len(grid2) or len(grid1[0]) != len(grid2[0]):
        raise ValueError("Grids must be of the same size.")
    
    merged_grid = create_grid(len(grid1), len(grid1[0]))
    for y in range(len(grid1)):
        for x in range(len(grid1[0])):
            merged_grid[y][x] = grid1[y][x] + grid2[y][x]
    
    return merged_grid

def add_grid(grid1, grid2):
    height1 = len(grid1)
    height2 = len(grid2)
    
    add_height = height1 + height2

    grid = create_grid(len(grid1[0]), add_height)

    for y in range(add_height):
        for x in range(len(grid1[0])):
            if y < height1:
                grid[y][x] = grid1[y][x]
            else:
                mod_y = y - height1
                grid[y][x] = grid2[mod_y][x]

    return grid

def create_grid(width, height) -> list[list[int]]:
    """ Create a two-dimensional grid of specified size. """
    return [[0 for _x in range(width)] for _y in range(height)]


def initialize_grid(grid, alive):
    """ Randomly set grid locations to on/off based on chance. """
    height = len(grid)
    width = len(grid[0])
    for row in range(height):
        for column in range(width):
            if random.random() <= alive:
                grid[row][column] = 1
            else:
                grid[row][column] = 0


def count_alive_neighbors(grid, x, y):
    """ Count neighbors that are alive. """
    height = len(grid)
    width = len(grid[0])
    alive_count = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            neighbor_x = x + i
            neighbor_y = y + j
            if i == 0 and j == 0:
                continue
            elif (
                neighbor_x < 0 or
                neighbor_y < 0 or
                neighbor_y >= height or
                neighbor_x >= width
            ):
                # Edges are considered alive. Makes map more likely to appear naturally closed.
                alive_count += 1
            elif grid[neighbor_y][neighbor_x] == 1:
                alive_count += 1
    return alive_count


def do_simulation_step(old_grid, death, birth):
    """ Run a step of the cellular automaton. """
    height = len(old_grid)
    width = len(old_grid[0])
    new_grid = create_grid(width, height)
    for x in range(width):
        for y in range(height):
                alive_neighbors = count_alive_neighbors(old_grid, x, y)
                if old_grid[y][x] == 1:
                    if alive_neighbors < death:
                        new_grid[y][x] = 0
                    else:
                        new_grid[y][x] = 1
                else:
                    if alive_neighbors > birth:
                        new_grid[y][x] = 1
                    else:
                        new_grid[y][x] = 0
    return new_grid


def do_simulation_step3(old_grid):
    """ Run a step of the cellular automaton. """
    height = len(old_grid)
    width = len(old_grid[0])
    new_grid = create_grid(width, height)
    for x in range(width):
        for y in range(height):
                alive_neighbors = count_alive_neighbors(old_grid, x, y)
                #print(f"alive {alive_neighbors}")
                if old_grid[y][x] == 1:

                    if alive_neighbors >= 4:
                        new_grid[y][x] = 1

                else:
                    if alive_neighbors > 5:
                        new_grid[y][x] = 1

    return new_grid

def do_simulation_step2(old_grid, alive=5):
    """ Run a step of the cellular automaton. """
    height = len(old_grid)
    width = len(old_grid[0])
    new_grid = create_grid(width, height)
    for x in range(width):
        for y in range(height):
                alive_neighbors = count_alive_neighbors(old_grid, x, y)
                #print(f"alive {alive_neighbors}")

                if alive_neighbors >= 5:
                    new_grid[y][x] = 1
                elif alive_neighbors <= 3:
                    new_grid[y][x] = 0
                
    return new_grid

def generate_spawn_platform(grid):

    height = len(grid)
    width = len(grid[0])
    for row in range(height):
        for column in range(width):

            if row in two_last_row:
                if column in entrences:
                    grid[row][column] = 0 # set the first row to 0 for entrance
                else:
                    grid[row][column] = 2 # set the first row to 2 for platform
    return grid

def generate_tunels(grid):

    height = len(grid)
    width = len(grid[0])
    
    y_limit = (250, 350)
    
    random_number = random.randint(250, 350)
    tunel_heith = 7 + random_number
    tunell = []

    for i in range(random_number, tunel_heith):
        tunell.append(i)

    def change(tunell):
        random_number = random.randint(-1, 1)
        if random_number != 0:
            for i in range(0, len(tunell)):
                tunell[i] += random_number
        return tunell
    
    for column in range(width):
        tunell = change(tunell)
        print(tunell)
        for row in range(height):
            
            if row in tunell:
                grid[row][column] = 0
                   

    return grid 

def print_grid(grid):
    for row in grid:
        print("".join("#" if cell else "." for cell in row))

def print_grid_neibors(grid):
    print_row: str = ""
    height = len(grid)
    width = len(grid[0])
    for row in range(height):
        for column in range(width):

            if grid[row][column] == 1:
                print_row = print_row +"#"
                
            else:
                print_row = print_row + "."
        print(print_row)
        print_row = ""

def initialize_grid2(alive=0.4):
    """ Randomly set grid locations to on/off based on chance. """

    grid = create_grid(150, 400)
    height = len(grid)
    width = len(grid[0])
    for row in range(height):

        alive += 0.0005

        for column in range(width):

            
            if random.random() <= alive:
                grid[row][column] = 1
            else:
                grid[row][column] = 0
    return grid


def flood_fill(grid):
    height = len(grid)
    width = len(grid[0])


    stack = [(0, 0)]
    count = 0

    while stack:
        x, y = stack.pop()

        print(not (0 <= x < width and 0 <= y < height))
        if not (0 <= x < width and 0 <= y < height):
            continue
        print(grid[y][x] != 0)
        if grid[y][x] != 0:
            continue

        #grid[y][x] = 1  # mark as visited
        count += 1

        stack.extend([
            (x + 1, y), (x - 1, y),
            (x, y + 1), (x, y - 1),
        ])
    
    return count





def count_fills(grid, min_cave_size=200):
    if not grid:
        return []

    rows, cols = len(grid), len(grid[0])
    visited = set()
    counts = []

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != 0 or (r, c) in visited:
                continue

            stack = [(r, c)]
            visited.add((r, c))
            cells = []

            while stack:
                cr, cc = stack.pop()
                cells.append((cr, cc))

                for nr, nc in ((cr - 1, cc), (cr + 1, cc),
                               (cr, cc - 1), (cr, cc + 1)):
                    if (0 <= nr < rows and 0 <= nc < cols
                            and grid[nr][nc] == 0
                            and (nr, nc) not in visited):
                        visited.add((nr, nc))
                        stack.append((nr, nc))

            count = len(cells)
            counts.append(count)

            if count < min_cave_size:
                for cr, cc in cells:
                    grid[cr][cc] = 1

    return counts



def connect_air(grid, radius=3):
    if not grid or not grid[0]:
        return grid

    rows, cols = len(grid), len(grid[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def connected_air():
        """Return all air cells connected to the first air cell."""
        start = next(
            ((r, c) for r in range(rows) for c in range(cols)
             if grid[r][c] == 0),
            None
        )
        if start is None:
            return set()

        seen = {start}
        queue = deque([start])
        while queue:
            r, c = queue.popleft()
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if (0 <= nr < rows and 0 <= nc < cols
                        and grid[nr][nc] == 0
                        and (nr, nc) not in seen):
                    seen.add((nr, nc))
                    queue.append((nr, nc))
        return seen

    while True:
        connected = connected_air()
        if not connected:
            return grid

        # 0-1 BFS: moving through air costs 0; carving a wall costs 1.
        dist = [[float("inf")] * cols for _ in range(rows)]
        parent = {}
        queue = deque()

        for r, c in connected:
            dist[r][c] = 0
            queue.appendleft((r, c))

        target = None
        while queue:
            r, c = queue.popleft()

            if grid[r][c] == 0 and (r, c) not in connected:
                target = (r, c)
                break

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if not (0 <= nr < rows and 0 <= nc < cols):
                    continue

                cost = 1 if grid[nr][nc] == 1 else 0
                new_dist = dist[r][c] + cost

                if new_dist < dist[nr][nc]:
                    dist[nr][nc] = new_dist
                    parent[(nr, nc)] = (r, c)
                    if cost == 0:
                        queue.appendleft((nr, nc))
                    else:
                        queue.append((nr, nc))

        if target is None:
            return grid  # All air is connected.

        # Carve the route to the newly reached air cell.
        # Collect the route from the target back to connected air.
        path = []
        cell = target
        while cell not in connected:
            path.append(cell)
            cell = parent[cell]

        # Widen it to 3 cells using a 3×3 brush.
        for r, c in path:
            for dr in range(-radius, radius + 1):
                for dc in range(-radius, radius + 1):
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        grid[nr][nc] = 0








def generate_map():
    '''grid1 = create_grid(GRID_WIDTH, GRID_HEIGHT)
    initialize_grid(grid1, CHANCE_TO_START_ALIVE)
    for step in range(NUMBER_OF_STEPS):
        grid1 = do_simulation_step(grid1, DEATH_LIMIT, BIRTH_LIMIT)

    grid2 = create_grid(GRID_WIDTH, GRID_HEIGHT)
    initialize_grid(grid2, CHANCE_TO_START_ALIVE_cave)
    for step in range(NUMBER_OF_STEPS):
        grid2 = do_simulation_step(grid2, DEATH_LIMIT_cave, BIRTH_LIMIT_cave)

    final_grid = grid2 + grid1

    final_grid = generate_spawn_platform(final_grid)

    final_grid = generate_tunels(final_grid)'''

    '''initilize_grid = initialize_grid2()
    for step in range(10):
        smooth_grid = do_simulation_step(initilize_grid, 5, 6)
    print_grid(smooth_grid)
    return smooth_grid'''

    '''grid = create_grid(150, 400)
    grid = initialize_grid2(alive=0.45)
    print_grid_neibors(grid)
    for step in range(20):
        grid = do_simulation_step(grid, 4, 4)
        #print("step", step)
    print_grid(grid)'''
    

    grid1 = create_grid(150, 200)
    grid2 = create_grid(150, 200)
    initialize_grid(grid1, alive=0.50)
    initialize_grid(grid2, alive=0.60)
    

    for step in range(4):
        grid2 = do_simulation_step(grid2, 4, 4)
    count_fills(grid2, 20)
    connect_air(grid2, radius=2)

    for step in range(10):
        grid1 = do_simulation_step(grid1, 4, 4)
    print(count_fills(grid1, 200))


    grid = add_grid(grid1, grid2)

    for step in range(2):
        grid = do_simulation_step(grid, 4, 4)

    
    #print("                     ")
    
    #print(count_fills(grid))  # [3, 3]

    connect_air(grid, radius=3)

    #print_grid(grid)

        
    return grid

generate_map()



