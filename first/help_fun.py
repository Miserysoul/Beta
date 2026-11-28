import arcade
import math

def get_mouse_word_cord(mouse_cord: tuple(float, float), camera) -> (int, int):
    world_x, world_y, world_z = camera.unproject(mouse_cord)
    return world_x, world_y

def degrees_to_vec2(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    x = math.cos(angle_radians)
    y = math.sin(angle_radians)
    return (x, y)

def rec_check(x, y, _list):
    
    for r in range(30, 50, 10):
        print(r)