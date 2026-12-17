import arcade 
import math
from help_fun import degrees_to_vec2
from help_fun import get_mouse_word_cord

light_min_range = 100
mod = 4


def get_light_properties(player_cord: (float, float), Wmouse_cord: (float, float)) -> tuple(float, float, vec2):

    def get_light_distance(player_cord: (int, int), Wmouse_cord: (int, int)) -> float:
        distance = math.dist(player_cord, Wmouse_cord)
        alter_distance = distance * mod
        return alter_distance
    
    def get_light_size(distace: float, distance_mod: int = 10) -> float:
        # mod distance
        modifide_distance = distace / distance_mod
        max_cone_size = 90
        min_cone_size = 2

        # reverse 
        cone_size = max_cone_size - modifide_distance

        if cone_size > max_cone_size:
            return max_cone_size
        elif cone_size < min_cone_size:
            return min_cone_size
        else:
            return cone_size

    def get_light_angle(player_cord: (float, float), Wmouse_cord: (float, float)) -> vec2:
        direction_x = Wmouse_cord[0] - player_cord[0]    
        direction_y = Wmouse_cord[1] - player_cord[1]

        angle = math.degrees(math.atan2(direction_y, direction_x))    
        vec2 = degrees_to_vec2(angle)
        return vec2

    light_distance = get_light_distance(player_cord, Wmouse_cord)
    light_size = get_light_size(light_distance)
    light_angle = get_light_angle(player_cord, Wmouse_cord)

    return light_distance, light_size, light_angle

def player_light_main(self, mouse_cord_cache=(1, 1)):

    #print(self.mouse_cord)
    # check if mouse moved
    if self.mouse_cord != mouse_cord_cache:
        # update cache
        mouse_cord_cache = self.mouse_cord

        # get mouse world cord
        mouse_cord = get_mouse_word_cord(self.mouse_cord, self.camera_sprites)
        # player cord
        player_cord = self.player_sprite.position

        lightP = get_light_properties(player_cord, mouse_cord)
        # give light properties
        self.light_distance, self.light_size, self.light_angle = lightP