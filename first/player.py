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


    def on_update(self, storage_box, physics_engine, block_list, mouse, box_list, move_list):
        # NOT RIGTH CLICK
        if arcade.MOUSE_BUTTON_RIGHT not in mouse["buttons"]:
            
            # if Holding block
            if self.block:

                sprite = arcade.check_for_collision(self.block, storage_box)
                if sprite:
                    self.block.visible = not self.block.visible
                    move_list.remove(self.block)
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

                index = move_list.index(self.block)

                physics_engine.apply_force(move_list[index], (force_x, force_y))


        if arcade.MOUSE_BUTTON_LEFT in mouse["buttons"]:

            box = target_check(mouse["cord"], box_list, self)
            if box in box_list:
                box.position = mouse["cord"]

    def mouse_click(self, mouse, box_list, block_list, physics_engine, wall_list, storage_box, move_list):

        ''' RIGHT CLICK '''
        if arcade.MOUSE_BUTTON_RIGHT in mouse["buttons"]:
            # check what we click on if storage box, block, nothing
            box = target_check(mouse["cord"], box_list, self)
            # storage box
            if box in box_list:
                self.block = storage_box.storage.pop()
                self.block.position = mouse["cord"]
                self.block.visible = not self.block.visible
                move_list.append(self.block)
                physics_engine.add_sprite(self.block,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")

            block = target_check2(mouse["cord"], [block_list, move_list], self)
            # block
            if block in block_list or move_list:
                if self.block != block:
                    if self.block:
                        # remove old block
                        move_list.remove(self.block)
                        physics_engine.remove_sprite(self.block)
                        block_list.append(self.block)
                        physics_engine.add_sprite(self.block,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)

                    # add new block
                    self.block = block
                    block_list.remove(self.block)
                    physics_engine.remove_sprite(self.block)
                    move_list.append(self.block)
                    physics_engine.add_sprite(self.block,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")
            # nothing
            else:
                if self.block:
                    # remove old block
                    move_list.remove(self.block)
                    physics_engine.remove_sprite(self.block)
                    block_list.append(self.block)
                    physics_engine.add_sprite(self.block,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)
                    self.block = None

        ''' LEFT CLICK '''
        if arcade.MOUSE_BUTTON_LEFT in mouse["buttons"]:
            WallBlock_list = [wall_list, block_list]
            # make check
            wall = target_check2(mouse["cord"], WallBlock_list, self)

            if wall in wall_list:
                # make wall into block
                wall_list.remove(wall)
                physics_engine.remove_sprite(wall)
                block_list.append(wall)
                physics_engine.add_sprite(wall,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)
            else:
                #print(wall)
                pass


            

    
        
        


def target_check(mouse_cord, _list, player) -> str | arcade.Sprite:

    sprite_list = arcade.SpriteList()
    for r in range(30, 50, 10):
        sprite_list.clear()
        walls_in_rec = rect_check(player.center_x, player.center_y, _list, r)
        
        while walls_in_rec:
            item = walls_in_rec.pop(0)  # Remove the first item from source_list
            sprite_list.append(item)  # Add the item to destination_list

        
        # target check wall list
        targets = arcade.get_sprites_at_point(mouse_cord, sprite_list)

        # if target acuarite
        if targets:
            target = targets[0]
            return target
            break

    if not sprite_list:
        return "no wall found"

def target_check2(mouse_cord, lists: list[arcade.SpriteList], player) -> str | arcade.Sprite:

    sprite_list = arcade.SpriteList()

    for _list in lists:
        walls_in_rec = rect_check(player.center_x, player.center_y, _list, 40)

        while walls_in_rec:
            item = walls_in_rec.pop(0)  # Remove the first item from source_list
            sprite_list.append(item)  # Add the item to destination_list

    # target check wall list
    targets = arcade.get_sprites_at_point(mouse_cord, sprite_list)

    # if target acuarite
    if targets:
        target = targets[0]
        angle = calc_angel(target.center_x, target.center_y, player.center_x, player.center_y)
        direction = angle_to_direction(angle)
        obstruction = test(direction, target.position)
        if len(obstruction) == 2:
            obstruction1, obstruction2 = obstruction
            test1 = arcade.get_sprites_at_point(obstruction1, sprite_list)
            test2 = arcade.get_sprites_at_point(obstruction2, sprite_list)
        else:
            test1 = arcade.get_sprites_at_point(obstruction, sprite_list)
        if test1 and test2:
            print("not mineble")
            return "not mineble"
        return target

    if not sprite_list:
        return "no wall found"

def calc_angel(start_x, start_y, end_x, end_y):
    # Calculate the direction (angle) in radians

    #direction = math.atan2(start_y - end_y, start_x - end_x)
    direction = math.atan2(end_y - start_y, end_x - start_x)
    
    # Convert the direction to degrees (optional)
    direction_degrees = math.degrees(direction)
    return direction_degrees

def rect_check(x, y, _list, range: int):
    rectange = arcade.types.XYRR(x, y, range, range)
    in_rec = arcade.get_sprites_in_rect(rectange, _list)
    return in_rec

def angle_to_direction(angle) -> str:
    # left 180 - 0 right
    # up -90 - 90 down
    if angle == 0:
        return "right"
    elif angle > 0 and angle < 90:
        return "right_up"
    elif angle == 90:
        return "up"
    elif angle > 90 and angle < 180:
        return "left_up"
    elif angle == 180:
        return left 
    elif angle < 0 and angle > -90:
        return "right_down"
    elif angle == -90:
        return "down"
    elif angle < -90 and angle > -180:
        return "left_down"
    elif angle == -180:
        return "left"

def test(direction, target):
    x, y = target
    if direction == "left_up":
        return (x - 10, y), (x, y + 10)
    if direction == "right_up":
        return (x + 10, y), (x, y + 10)
    if direction == "left_down":
        return (x - 10, y), (x, y - 10)
    if direction == "right_down":
        return (x + 10, y), (x, y - 10)
    if direction == "left":
        return (x - 10, y), 
    if direction == "up":
        return (x, y + 10)
    if direction == "right":
        return (x + 10, y)
    if direction == "down":
        return (x, y - 10)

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


    