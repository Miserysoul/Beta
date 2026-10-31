import arcade
import math

# needs to change
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

SCALE = 0.5
MOVEMENT_SPEED = 100
MINE_DISTANCE = 50

# Gravity
GRAVITY = 2

# CORNER_STEP = 3

class Player(arcade.Sprite):
    def __init__(self):

        player_texture = arcade.make_circle_texture(100, arcade.color.RED)
        super().__init__(player_texture, scale=SCALE)

        # track key presses
        self.move_direction = {"left": False, "right": False}
        self.jump = False

    def move_player(self, physics_engine, delta_time: float = 1/60):

        """ Move the player """

        force = (0, 0)

        # left
        if self.move_direction["left"] and not self.move_direction["right"]:
            physics_engine.apply_force(self, (-100, 0))
        # right
        if self.move_direction["right"] and not self.move_direction["left"]:
            physics_engine.apply_force(self, (100, 0))
        # up 
        if self.jump:
            physics_engine.apply_impulse(self, impulse=(0, 100))
            self.jump = False
        

    def handle_key_press(self, key):

        if key == arcade.key.A:
            self.move_direction["left"] = True
        if key == arcade.key.D:
            self.move_direction["right"] = True
        if key == arcade.key.W:
            self.jump = True

    def handle_key_release(self, key):
        
        if key == arcade.key.A:
            self.move_direction["left"] = False
        if key == arcade.key.D:
            self.move_direction["right"] = False

    def on_mouse_press(self, x, y, button, key_modifiers, physics_engine, wall_list, camera_sprites):

        if button == arcade.MOUSE_BUTTON_LEFT:
            # Convert screen coordinates to world coordinates
            world_x, world_y, world_z = camera_sprites.unproject((x, y))
            # find target wall
            target_wall = arcade.get_sprites_at_point((world_x, world_y), wall_list)
            
            # not empty
            if target_wall:
                kill = target_wall[0]
                distance = arcade.get_distance_between_sprites(self, kill)
                print(distance)
                if distance > MINE_DISTANCE:
                    print("too far")
                else:
                    wall_list.remove(kill)
                    physics_engine.remove_sprite(kill)

    def on_mouse_motion(self, mouse_word_cord, dx: int, dy: int,):
        
        distance = math.dist(self.position, (mouse_word_cord))    
        print(distance)






    '''def corner_skip(self, wall_list):

        """ Corner skip """
        # Get the width and height of the sprite
        width = self.width
        height = self.height
        detection = 2

        left_x = self.center_x - width / 2 - detection
        left_down_y = self.center_y - (height / 2)
        left_up_y = self.center_y + (height / 2)

        # Check for collisions in all four directions
        collision_left_down = arcade.get_sprites_at_point((left_x, left_down_y), wall_list)
        collision_left_up = arcade.get_sprites_at_point((left_x, left_up_y), wall_list)
        collision_center = arcade.get_sprites_at_point((left_x, self.center_y), wall_list)
        #collision_right = arcade.get_sprites_at_point((self.center_x + 20, self.center_y), wall_list)
        #collision_up = arcade.get_sprites_at_point((self.center_x, self.center_y + 20), wall_list)
        #collision_down = arcade.get_sprites_at_point((self.center_x, self.center_y - 20), wall_list)

        # Determine the direction to move based on collisions
        if collision_left_down and not collision_center and arcade.key.A in self.pressed_keys:
            self.change_y += 1 * MOVEMENT_SPEED'''


    