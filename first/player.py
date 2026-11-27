import arcade
import math

# needs to change
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

SCALE = 0.5
MOVEMENT_SPEED = 100

mine_distance = 50 

# CORNER_STEP = 3



class Player(arcade.Sprite):
    def __init__(self):

        player_texture = arcade.make_circle_texture(100, arcade.color.RED)
        super().__init__(player_texture, scale=SCALE)

        # track key presses
        self.move_direction = {"left": False, "right": False}
        self.jump = False
        self.block = None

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


    def on_update(self, storage_box, physics_engine, block_list, mouse):
        # NOT RIGTH CLICK
        if arcade.MOUSE_BUTTON_RIGHT not in mouse["buttons"]:
            
            # if Holding block
            if self.block:

                sprite = arcade.check_for_collision(self.block, storage_box)
                if sprite:
                    self.block.visible = not self.block.visible
                    block_list.remove(self.block)
                    storage_box.storage.append(self.block)
                    physics_engine.remove_sprite(self.block)
                    self.block.position = storage_box.position
                    self.block = None

        # while graging mouse
        if mouse["drag"] and arcade.MOUSE_BUTTON_RIGHT in mouse["buttons"]:

            # if Holding block
            if self.block:

                body = physics_engine.get_physics_object(self.block).body
                wall_x, wall_y = self.block.position
                mouse_x, mouse_y = mouse["cord"]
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

                index = block_list.index(self.block)

                physics_engine.apply_force(block_list[index], (force_x, force_y))

    def mouse_click(self, mouse, box_list, block_list, physics_engine, wall_list, storage_box):

        ''' RIGHT CLICK '''
        if arcade.MOUSE_BUTTON_RIGHT in mouse["buttons"]:
            # check what we click on if storage box, block, nothing
            box = target_check(mouse["cord"], box_list, self)
            print(box, box in box_list)
            # storage box
            if box in box_list:
                self.block = storage_box.storage.pop()
                self.block.position = mouse["cord"]
                self.block.visible = not self.block.visible
                block_list.append(self.block)
                physics_engine.add_sprite(self.block,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")
            else:
                print(box)

            block = target_check(mouse["cord"], block_list, self)
            # block
            print(block, block in block_list)
            if block in block_list:
                if self.block != block:
                    if self.block:
                        # remove old block
                        physics_engine.remove_sprite(self.block)
                        physics_engine.add_sprite(self.block,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)

                    # add new block
                    self.block = block
                    physics_engine.remove_sprite(self.block)
                    physics_engine.add_sprite(self.block,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")
            # nothing
            else:
                if self.block:
                    # remove old block
                    physics_engine.remove_sprite(self.block)
                    physics_engine.add_sprite(self.block,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)
                    self.block = None

        ''' LEFT CLICK '''
        if arcade.MOUSE_BUTTON_LEFT in mouse["buttons"]:
            # make check
            wall = target_check(mouse["cord"], wall_list, self)

            if wall in wall_list:
                # make wall into block
                wall_list.remove(wall)
                physics_engine.remove_sprite(wall)
                block_list.append(wall)
                physics_engine.add_sprite(wall,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)
            else:
                print(wall)
            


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


    