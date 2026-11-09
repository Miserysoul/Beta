import random
import arcade
import timeit
import math

# Sprite scaling. Make this larger, like 0.5 to zoom in and add
# 'mystery' to what you can see. Make it smaller, like 0.1 to see
# more of the map.
SPRITE_SCALING = 1
SPRITE_SIZE = 10 * SPRITE_SCALING

# How big the grid is
GRID_WIDTH = 200
GRID_HEIGHT = 200
two_last_row = (GRID_HEIGHT - 1, GRID_HEIGHT - 2)
midle_calc = GRID_WIDTH / 2
entrences = [midle_calc, midle_calc - 1]
max_x = int(GRID_WIDTH * SPRITE_SIZE)
max_y = int(GRID_HEIGHT * SPRITE_SIZE)

# Parameters for cellular automata
CHANCE_TO_START_ALIVE = 0.4
DEATH_LIMIT = 3
BIRTH_LIMIT = 4
NUMBER_OF_STEPS = 4




# How big the window is
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

# How fast the camera pans to the player. 1.0 is instant.
CAMERA_SPEED = 0.1
# How close the player can get to the edge before we scroll.
VIEWPORT_MARGIN = 300
CAMERA_ZOOM = 1

# player 
MINE_DISTANCE = 50

def create_grid(width, height):
    """ Create a two-dimensional grid of specified size. """
    return [[0 for _x in range(width)] for _y in range(height)]


def initialize_grid(grid):
    """ Randomly set grid locations to on/off based on chance. """
    height = len(grid)
    width = len(grid[0])
    for row in range(height):
        for column in range(width):

            if row in two_last_row:
                if column in entrences:
                    grid[row][column] = 0 # set the first row to 0 for entrance
                else:
                    grid[row][column] = 2 # set the first row to 2 for platform

            elif random.random() <= CHANCE_TO_START_ALIVE:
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

def do_simulation_step(old_grid):
    """ Run a step of the cellular automaton. """
    height = len(old_grid)
    width = len(old_grid[0])
    new_grid = create_grid(width, height)
    for x in range(width):
        for y in range(height):
            if y in two_last_row:
                new_grid[y][x] = old_grid[y][x]  # Preserve the first row
            else:
                alive_neighbors = count_alive_neighbors(old_grid, x, y)
                if old_grid[y][x] == 1:
                    if alive_neighbors < DEATH_LIMIT:
                        new_grid[y][x] = 0
                    else:
                        new_grid[y][x] = 1
                else:
                    if alive_neighbors > BIRTH_LIMIT:
                        new_grid[y][x] = 1
                    else:
                        new_grid[y][x] = 0
    return new_grid

def degrees_to_vec2(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    x = math.cos(angle_radians)
    y = math.sin(angle_radians)
    return (x, y)