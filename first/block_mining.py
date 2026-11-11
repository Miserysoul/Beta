import math
import arcade
from help_fun import get_mouse_word_cord
 
mine_distance = 50 


def target_check(mouse_cord, wall_list, player) -> str | arcade.Sprite:

    # target check wall list
    target_walls = arcade.get_sprites_at_point(mouse_cord, wall_list)

    # if target acuarite
    if target_walls:
        target_wall = target_walls[0]
        distance = arcade.get_distance_between_sprites(player, target_wall)

        # check if in reach
        if distance > mine_distance:
            return "out of reach"
        else:
            return target_wall
    else:
        return "no wall found"

def xxxx(Mbutton, Wmouse_cord, wall_list, block_list, physics_engine, player) -> (list[Sprite], list[Sprite]) | str | (float, float):

    print(Mbutton)
    
        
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




def block_moving_main(self, block=None):

    # get mouse world cord
    Wmouse_cord = get_mouse_word_cord(self.mouse_cord, self.camera_sprites)

    # if left or right mouse button
    if self.mouse_button == arcade.MOUSE_BUTTON_LEFT:
        # make check
        wall = target_check(Wmouse_cord, self.wall_list, self.player_sprite)
        if isinstance(wall, arcade.Sprite):
            # make wall into block
            self.wall_list.remove(wall)
            self.physics_engine.remove_sprite(wall)
            self.block_list.append(wall)
            self.physics_engine.add_sprite(wall,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")
        else:
            print(wall)

    if self.mouse_button == arcade.MOUSE_BUTTON_RIGHT:
        # check if block is on cursor
        answer = target_check(Wmouse_cord, self.block_list, self.player_sprite)
        
        if isinstance(answer, arcade.Sprite):
            block = answer
        else:
            print(answer)


    if self.mouse_button == arcade.MOUSE_BUTTON_RIGHT and not self.mouse_release and block:

            print("moving")
        
            body = self.physics_engine.get_physics_object(block).body

            wall_x, wall_y = block.position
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

            self.physics_engine.apply_force(self.block_list[0], (force_x, force_y))
            

    #wall_block = xxxx(Mbutton, Wmouse_cord, wall_list, block_list, physics_engine, player)

class Mining:

    def __init__(self):

        self.block = "hej"
    
    def make_block(self, mouse_button, mouse_cord, wall_list, player, block_list, physics_engine):

        # if left or right mouse button
        if mouse_button == arcade.MOUSE_BUTTON_LEFT:
            # make check
            wall = target_check(mouse_cord, wall_list, player)
            if isinstance(wall, arcade.Sprite):
                # make wall into block
                wall_list.remove(wall)
                physics_engine.remove_sprite(wall)
                block_list.append(wall)
                physics_engine.add_sprite(wall,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")
            else:
                print(wall)
                print(self.Wmouse_cord)
                print(self.block)

    def mark_block(self, mouse_button, mouse_cord, player, block_list,):

        if mouse_button == arcade.MOUSE_BUTTON_RIGHT:
            # check if block is on cursor
            answer = target_check(mouse_cord, block_list, player)
            
            if isinstance(answer, arcade.Sprite):
                self.block = answer
                print("success")
            else:
                print(answer)

    def move_block():

        if self.mouse_button == arcade.MOUSE_BUTTON_RIGHT and not self.mouse_release and block:

            print("moving")
        
            body = self.physics_engine.get_physics_object(block).body

            wall_x, wall_y = block.position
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

            self.physics_engine.apply_force(self.block_list[0], (force_x, force_y))