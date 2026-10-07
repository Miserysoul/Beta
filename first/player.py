import arcade
import math
import pymunk

# needs to change
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

MOVEMENT_SPEED = 500

# Gravity
GRAVITY = 2

# CORNER_STEP = 3

class Player(arcade.Sprite):
    def __init__(self):

        player_texture = arcade.make_circle_texture(100, arcade.color.RED)
        super().__init__(player_texture, scale=0.25)

        # track key presses
        self.pressed_keys = []
        self.move_direction = {
            arcade.key.W: (0, 1),
            arcade.key.S: (0, -1),
            arcade.key.A: (-1, 0),
            arcade.key.D: (1, 0),
        }

    def move_player(self, physics_engine, delta_time: float = 1/60):

        """ Move the player """

        force = (0, 0)

        # check if not empty
        if self.pressed_keys:

            # extract key    
            key = self.pressed_keys[-1]

            # get direction
            direction = self.move_direction.get(key)

            # check if there is direction 
            if direction is not None:   
                dx, dy = direction

                # calc speed
                current_dx = dx * MOVEMENT_SPEED
                current_dy = dy * MOVEMENT_SPEED

                force = (current_dx, current_dy)
                                    
                # move sprite
                physics_engine.apply_force(self, (force))

        # Move player.
        


        '''self.change_x = 0
        self.change_y = -GRAVITY

        # check if not empty
        if self.pressed_keys:

            # extract key    
            key = self.pressed_keys[-1]

            # get direction
            direction = self.move_direction.get(key)

            # check if there is direction 
            if direction is not None:   
                dx, dy = direction
                                    
                # move sprite
                self.center_x += dx * MOVEMENT_SPEED
                self.center_y += dy * MOVEMENT_SPEED

                self.change_x += dx * MOVEMENT_SPEED
                self.change_y += dy * MOVEMENT_SPEED'''

    def handle_key_press(self, key):

        if key in self.move_direction:        
            # Remove it first so pressing it again makes it the newest key        
            if key in self.pressed_keys:            
                self.pressed_keys.remove(key)
        self.pressed_keys.append(key)

    def handle_key_release(self, key):
        
        if key in self.pressed_keys:        
            self.pressed_keys.remove(key)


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


    