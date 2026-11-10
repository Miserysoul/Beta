import math
import arcade

light_min_range = 50    
mine_distance = 50 


def get_mouse_word_cord(mouse_cord: tuple(float, float), camera) -> (int, int):
    world_x, world_y, world_z = camera.unproject(mouse_cord)
    return world_x, world_y

def get_light_properties(player_cord, Wmouse_cord):

    def get_light_distance(player_cord: (int, int), Wmouse_cord: (int, int)) -> float:
        distance = math.dist(player_cord, (Wmouse_cord))
        return distance + light_min_range
    
    def get_light_size(distace: float, distance_mod: int = 6) -> float:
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

    def get_light_angle(player_cord: (int, int), Wmouse_cord: (int, int)) -> Vec2:
        direction_x = Wmouse_cord[0] - player_cord[0]    
        direction_y = Wmouse_cord[1] - player_cord[1]

        angle = math.degrees(math.atan2(direction_y, direction_x))    
        vec2 = degrees_to_vec2(angle)
        return vec2

    light_distance = get_light_distance(player_cord, Wmouse_cord)
    light_size = get_light_size(light_distance)
    light_angle = get_light_angle(player_cord, Wmouse_cord)

    return light_distance, light_size, light_angle

def xxxx(Mbutton, Wmouse_cord, wall_list, block_list, physics_engine, player) -> (list[Sprite], list[Sprite]) | str | (float, float):

    print(Mbutton)
    # if left or right mouse button
    if Mbutton == arcade.MOUSE_BUTTON_LEFT:
        # target check wall list
        target_walls = arcade.get_sprites_at_point(Wmouse_cord, wall_list)

        # if target acuarite
        if target_walls:
            target_wall = target_walls[0]
            distance = arcade.get_distance_between_sprites(player, target_wall)

            # check if in reach
            if distance > mine_distance:
                return "out of reach"
            else:
                wall_list.remove(target_wall)
                physics_engine.remove_sprite(target_wall)
                block_list.append(target_wall)
                physics_engine.add_sprite(target_wall,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")
                return wall_list, block_list
        else:
            return "no wall found"
        
    if Mbutton == arcade.MOUSE_BUTTON_RIGHT:
        # target check block list
        target_blocks = arcade.get_sprites_at_point(Wmouse_cord, block_list)
        
        if target_blocks:
            target_block = target_blocks[0]
            
            body = physics_engine.get_physics_object(target_block).body

            wall_x, wall_y = target_block.position
            mouse_x, mouse_y = Wmouse_cord
            boost = 0.25
            force_x = 20 * (mouse_x - wall_x) - 8 * body.velocity.x
            force_y = 20 * (mouse_y - wall_y) - 8 * body.velocity.y

            # Limit force so the sprite doesn't accelerate too violently.
            max_force = 2000
            magnitude = math.hypot(force_x, force_y)
            if magnitude > max_force:
                scale = max_force / magnitude
                force_x *= scale
                force_y *= scale

            return force_x, force_y
        
        return "no wall found"

    return "nothing"

def target_move_wall(mouse_cord: (int, int), move_wall_list: list(Sprite)) -> Sprite | None:
    if buttons == arcade.MOUSE_BUTTON_RIGHT:
        # find target wall
        target_move_walls = arcade.get_sprites_at_point(mouse_cord, move_wall_list)

        if target_move_walls:
            return target_move_walls[0]

def xxx():
    if self.move_wall:
        body = self.physics_engine.get_physics_object(self.move_wall).body

        wall_x, wall_y = self.move_wall.position
        mouse_x, mouse_y = self.Wmouse_cord
        boost = 0.25
        force_x = 20 * (mouse_x - wall_x) - 8 * body.velocity.x
        force_y = 20 * (mouse_y - wall_y) - 8 * body.velocity.y

        # Limit force so the sprite doesn't accelerate too violently.
        max_force = 2000
        magnitude = math.hypot(force_x, force_y)
        if magnitude > max_force:
            scale = max_force / magnitude
            force_x *= scale
            force_y *= scale

        self.physics_engine.apply_force(self.move_wall_list[0], (force_x, force_y))
        print("moving")

def degrees_to_vec2(angle_degrees):
    angle_radians = math.radians(angle_degrees)
    x = math.cos(angle_radians)
    y = math.sin(angle_radians)
    return (x, y)


def main(mouse_cord: tuple(float, float), player_cord: tuple(float, float), camera, Mbutton, wall_list, block_list, physics_engine, player) -> tuple(float, float, Vec2):
    # get mouse world cord
    Wmouse_cord = get_mouse_word_cord(mouse_cord, camera)

    # if Wmouse cord change calc light distance and spread and update it
    # update all time
    lightP = get_light_properties(player_cord, Wmouse_cord)

    wall_block = xxxx(Mbutton, Wmouse_cord, wall_list, block_list, physics_engine, player)

    return lightP, wall_block