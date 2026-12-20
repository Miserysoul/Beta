import arcade
import math

# needs to change
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720

SCALE = 0.5
MOVEMENT_SPEED = 100

mine_distance = 50 
mining_time = 1
block_limit = 2
stone_limit = 4

# CORNER_STEP = 3



class Player(arcade.Sprite):
    def __init__(self):

        player_texture = arcade.make_circle_texture(100, arcade.color.RED)
        super().__init__(player_texture, scale=SCALE)

        # track key presses
        self.move_direction = {"left": False, "right": False}
        self.jump = False
        self.block = []
        self.tool = None
        self.time = 0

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

        if key == arcade.key.KEY_1:
            self.tool = None
        if key == arcade.key.KEY_2:
            self.tool = "pickaxe"
            print(self.tool)
        if key == arcade.key.KEY_3:
            self.tool = "shovel"
            print(self.tool)
        if key == arcade.key.KEY_4:
            self.tool = "hammer"
            print(self.tool)

    def handle_key_release(self, key):
        
        if key == arcade.key.A:
            self.move_direction["left"] = False
        if key == arcade.key.D:
            self.move_direction["right"] = False


    def on_update(self, delta_time, physics_engine, mouse, targets, rock_list):
        # NOT RIGTH CLICK and Holding block
        if arcade.MOUSE_BUTTON_RIGHT not in mouse["buttons"] and targets["moveL"]:

            for mblock in targets["moveL"]:
                # only work if there is one storage box targets["boxL"][0]
                sprite = arcade.check_for_collision(mblock, targets["boxL"][0])
                if sprite:
                    mblock.visible = False
                    targets["moveL"].remove(mblock)
                    targets["boxL"][0].storage.append(mblock)
                    physics_engine.remove_sprite(mblock)
                    mblock.position = targets["boxL"][0].position
                    mblock = None

        # while graging mouse
        if self.tool == "shovel":
            if mouse["drag"] and arcade.MOUSE_BUTTON_RIGHT in mouse["buttons"]:

                # if Holding block
                holding_blox_in_range = rect_check(self.center_x, self.center_y, targets["moveL"], 40)
                if holding_blox_in_range:

                    for mblock in holding_blox_in_range:

                        body = physics_engine.get_physics_object(mblock).body
                        wall_x, wall_y = mblock.position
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

                        #index = targets["moveL"].index(self.block)

                        physics_engine.apply_force(mblock, (force_x, force_y))


        if arcade.MOUSE_BUTTON_LEFT in mouse["buttons"]:

            target = target_check3(mouse["cord"], targets, self)

            if self.tool == "pickaxe":
                if target in targets["wallL"]:
                    # timer
                    target.destruction = max(0, target.destruction - delta_time)
                    if target.destruction <= 0:
                        # destroy block to rocks
                        target.crumble(physics_engine, targets["rockL"])
                        '''# make wall into block
                        targets["wallL"].remove(target)
                        physics_engine.remove_sprite(target)
                        targets["blockL"].append(target)
                        physics_engine.add_sprite(target,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)'''
                        self.time = 0

            # shovel
            if self.tool == "shovel":
                # move block to move block
                if target in targets["blockL"]:
                    if len(targets["moveL"]) >= block_limit:
                        # pop old block
                        old = targets["moveL"].pop(0)
                        physics_engine.remove_sprite(old)
                        targets["blockL"].append(old)
                        physics_engine.add_sprite(old,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)

                    # add new block
                    targets["blockL"].remove(target)
                    physics_engine.remove_sprite(target)
                    targets["moveL"].append(target)
                    physics_engine.add_sprite(target,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")

                # move rock to move block
                if target in targets["rockL"]:
                    if len(targets["moveL"]) >= stone_limit:
                        # pop old stone
                        old = targets["moveL"].pop(0)
                        physics_engine.remove_sprite(old)
                        targets["rockL"].append(old)
                        physics_engine.add_sprite(old,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)

                    # add new block
                    targets["rockL"].remove(target)
                    physics_engine.remove_sprite(target)
                    targets["moveL"].append(target)
                    physics_engine.add_sprite(target,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")

            # test tool
            if self.tool == "":
                if target in targets["wallL"]:
                    target.crumble(physics_engine, targets["rockL"])

            if target in targets["boxL"]:
                target.position = mouse["cord"]
        
        if self.tool != "shovel" and targets["moveL"]:
            for target in targets["moveL"]:
                old = targets["moveL"].pop(0)
                physics_engine.remove_sprite(old)
                targets["blockL"].append(old)
                physics_engine.add_sprite(old,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)


    def mouse_click(self, mouse, physics_engine, targets):
        
        # Find target
        target = target_check3(mouse["cord"], targets, self)

        if arcade.MOUSE_BUTTON_RIGHT in mouse["buttons"]:
            
            # box
            if target in targets["boxL"]:
                if len(target.storage) > 0:
                    self.block = target.storage.pop()
                    self.block.position = mouse["cord"]
                    self.block.visible = not self.block.visible
                    targets["moveL"].append(self.block)
                    physics_engine.add_sprite(self.block,  moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="moving_wall")




def target_check3(mouse_cord: tuple(int, int), targets, player: arcade.Sprite) -> str | arcade.Sprite:

    sprite_list = arcade.SpriteList()

    for _list in targets.values():
        if _list == targets["moveL"]:
            continue
        walls_in_rec = rect_check(player.center_x, player.center_y, _list, 40)

        while walls_in_rec:
            item = walls_in_rec.pop(0)  # Remove the first item from source_list
            sprite_list.append(item)  # Add the item to destination_list

    # target check wall list
    sprites = arcade.get_sprites_at_point(mouse_cord, sprite_list)


    # if target acuarite
    if sprites:
        target = sprites[0]
        target_size = find_group(target, targets)
        angle = calc_angel(target.center_x, target.center_y, player.center_x, player.center_y)
        direction = angle_to_direction(angle)
        obstruction = test_direction(direction, target.position, target_size)
        if len(obstruction) == 2:
            obstruction1, obstruction2 = obstruction
            test1 = arcade.get_sprites_at_point(obstruction1, sprite_list)
            test2 = arcade.get_sprites_at_point(obstruction2, sprite_list)
        else:
            test1 = arcade.get_sprites_at_point(obstruction[0], sprite_list)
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

def rect_check(x, y, _list, range: int) -> list(Sprite) | None:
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

def test_direction(direction: str, target_cord: (int, int), target_size: int) -> ((int, int)) | ((int, int), (int, int)):

    x, y = target_cord
    
    test_distance = target_size + 5
    if direction == "left_up":
        return (x - test_distance, y), (x, y + test_distance)
    if direction == "right_up":
        return (x + test_distance, y), (x, y + test_distance)
    if direction == "left_down":
        return (x - test_distance, y), (x, y - test_distance)
    if direction == "right_down":
        return (x + test_distance, y), (x, y - test_distance)
    if direction == "left":
        return ((x - test_distance, y),)
    if direction == "up":
        return ((x, y + test_distance),)
    if direction == "right":
        return ((x + test_distance, y),)
    if direction == "down":
        return ((x, y - test_distance),)

def find_group(target, target_list):

    if target in target_list["wallL"]:
        return 5
    if target in target_list["blockL"]:
        return 5
    if target in target_list["rockL"]:
        return 2
    if target in target_list["boxL"]:
        return 25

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
