import arcade
import math
from pyglet.math import Vec2
from cave_constance import *
from player import Player
# from arcade.future.light import Light, LightLayer
from arcade.experimental import Shadertoy
from block_mining import Mining
from light import player_light_main
from help_fun import *
from storage import Storage_box

class GameView(arcade.View):
    """
    Main application class.
    """

    def __init__(self):
        super().__init__()

        self.grid = None
        self.wall_list = None
        self.background_list = None
        self.player_list = None
        self.player_sprite = None
        self.draw_time = 0
        self.processing_time = 0

        # physic engin advanced
        self.physics_engine = arcade.PymunkPhysicsEngine(gravity=(0, -200))

        self.sprite_count_text = None
        self.draw_time_text = None
        self.processing_time_text = None

        # Create the cameras. One for the GUI, one for the sprites.
        # We scroll the 'sprite world' but not the GUI.
        self.camera_sprites = arcade.Camera2D(zoom=CAMERA_ZOOM)
        self.camera_gui = arcade.Camera2D()

        self.window.background_color = arcade.color.BLACK

       # The shader toy and 'channels' we'll be using
        self.shadertoy = None
        self.channel0 = None
        self.channel1 = None
        self.load_shader()

        # light
        self.light_distance = 300
        self.light_angle = (1.0, 0.0)
        self.light_size = 1
        self.lightP = []



        # mouse
        self.mouse_cord = (0, 0)
        self.Wmouse_cord = None
        self.mouse_button = None
        self.mouse_drag = False
        self.mouse_release = True
        self.mouse = {"click": False, "drag": False, "buttons": [], "cord": (0, 0)}

        # moving block colision
        self.block_colision = True
        

        

    def setup(self):
        self.wall_list = arcade.SpriteList(use_spatial_hash=True)
        self.block_list = arcade.SpriteList()
        self.moving_block = arcade.SpriteList()
        self.player_list = arcade.SpriteList()
        self.box_list = arcade.SpriteList()

        self.grid = generate_map()

        # Create sprites based on 2D grid
        # Each grid location is a sprite.
        for row in range(MAP_HEIGHT):
            for column in range(MAP_WIDTH):
                
                # cave
                if self.grid[row][column] == 1:
                    dirt = arcade.SpriteSolidColor(SPRITE_SIZE, SPRITE_SIZE, 
                                                    column * SPRITE_SIZE + SPRITE_SIZE / 2,
                                                    row * SPRITE_SIZE + SPRITE_SIZE / 2,
                                                    arcade.color.ORANGE)
                    self.wall_list.append(dirt)

                # spawn platform
                elif self.grid[row][column] == 2:
                    stone = arcade.SpriteSolidColor(SPRITE_SIZE, SPRITE_SIZE, 
                                                    column * SPRITE_SIZE + SPRITE_SIZE / 2,
                                                    row * SPRITE_SIZE + SPRITE_SIZE / 2,
                                                    arcade.color.GRAY)
                    self.wall_list.append(stone)
                    
                
        # storage box
        self.storage_box = Storage_box()
        self.box_list.append(self.storage_box)

        # Set up the player
        self.player_sprite = Player()
        self.player_list.append(self.player_sprite)

        # postion Player
        self.player_sprite.position = (max_x / 2, max_y + 50)
        self.storage_box.position = (max_x / 2, max_y + 50)

        # Draw info on the screen
        sprite_count = len(self.wall_list)
        output = f"Sprite Count: {sprite_count:,}"
        self.sprite_count_text = arcade.Text(output,
                                             20,
                                             self.window.height - 20,
                                             arcade.color.WHITE, 16)

        output = "Drawing time:"
        self.draw_time_text = arcade.Text(output,
                                          20,
                                          self.window.height - 40,
                                          arcade.color.WHITE, 16)

        output = "Processing time:"
        self.processing_time_text = arcade.Text(output,
                                                20,
                                                self.window.height - 60,
                                                arcade.color.WHITE, 16)

        # Add the sprite to the physics engine
        self.physics_engine.add_sprite(self.player_sprite, mass=1, damping=0.99, friction=0.5, moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF, collision_type="player")
        
        # add walls
        self.physics_engine.add_sprite_list(self.wall_list, body_type=2, collision_type="wall")
        self.physics_engine.add_sprite_list(self.block_list, body_type=0, collision_type="moving_wall")
        self.physics_engine.add_sprite_list(self.moving_block, body_type=0, collision_type="moving_wall")

        # camera
        self.scroll_to_player(1.0)

        

    def load_shader(self):
        # Size of the window
        window_size = self.window.get_size()

        # Create the shader toy, passing in a path for the shader source
        self.shadertoy = Shadertoy.create_from_file(window_size, "first/step_01.glsl")

        # Create the channels 0 and 1 frame buffers.
        # Make the buffer the size of the window, with 4 channels (RGBA)
        self.channel0 = self.shadertoy.ctx.framebuffer(
            color_attachments=[self.shadertoy.ctx.texture(window_size, components=4)]
        )
        self.channel1 = self.shadertoy.ctx.framebuffer(
            color_attachments=[self.shadertoy.ctx.texture(window_size, components=4)]
        )

        # Assign the frame buffers to the channels
        self.shadertoy.channel_0 = self.channel0.color_attachments[0]
        self.shadertoy.channel_1 = self.channel1.color_attachments[0]

    def on_draw(self):
        """ Render the screen. """

        self.camera_sprites.use()

        # Start timing how long this takes
        draw_start_time = timeit.default_timer()

        # Select the channel 0 frame buffer to draw on
        self.channel0.use()
        self.channel0.clear()
        # make wall shadow
        self.wall_list.draw(pixelated=True)
        self.block_list.draw()
        

        ''' shader colors '''
        self.channel1.use()
        self.channel1.clear(color=arcade.color.LIGHT_BLUE)

        # background
        red_rectangle = arcade.draw_lbwh_rectangle_filled(0, 0, max_x, max_y, arcade.color.BROWN)

        # walls
        self.wall_list.draw(pixelated=True)  # Add the walls to the color image
        self.block_list.draw()
        self.moving_block.draw()

        # Select this window to draw on
        self.window.use()

        # This command should happen before we start drawing. It will clear
        # the screen to the background color, and erase what we drew last frame.
        # Clear to background color
        self.clear()

        # Calculate the light position. We have to subtract the camera position
        # from the player position to get screen-relative coordinates.
        left, bottom = self.camera_sprites.bottom_left
        p = ((self.player_sprite.position[0] - left) * CAMERA_ZOOM,
             (self.player_sprite.position[1] - bottom) * CAMERA_ZOOM)

        # 

        # Run the shader and render to the window
        self.shadertoy.program['lightPosition'] = p
        #self.shadertoy.program["lightSize"] = 60  # smaller radius
        self.shadertoy.program["conelightSize"] = self.light_distance
        self.shadertoy.program["lightDirection"] = self.light_angle
        self.shadertoy.program["coneSize"] = self.light_size
        self.shadertoy.render()

        # Draw the player
        self.player_list.draw()

        # Draw box
        self.box_list.draw()

        # Draw reach
        mouse_x, mouse_y = self.mouse["cord"]
        arcade.draw_line(self.player_sprite.center_x, self.player_sprite.center_y, mouse_x, mouse_y, arcade.color.BABY_BLUE)
        #rectange = arcade.types.XYRR(self.player_sprite.center_x, self.player_sprite.center_y, 30, 30)
        #arcade.draw_rect_outline(rectange, arcade.color.CORNFLOWER_BLUE)
        #rectange = arcade.types.XYRR(self.player_sprite.center_x, self.player_sprite.center_y, 40, 40)
        #arcade.draw_rect_outline(rectange, arcade.color.CORNFLOWER_BLUE)
        

        # Draw the movable walls hit box
        self.block_list.draw_hit_boxes(color=arcade.color.RED, line_thickness=0.5)
        

        # Select the (unscrolled) camera for our GUI
        self.camera_gui.use()

        self.sprite_count_text.draw()
        output = f"Drawing time: {self.draw_time:.3f}"
        self.draw_time_text.text = output
        self.draw_time_text.draw()
        output = f"Processing time: {self.processing_time:.3f}"
        self.processing_time_text.text = output
        self.processing_time_text.draw()

        self.draw_time = timeit.default_timer() - draw_start_time

    def on_key_press(self, key, modifiers):
        """Called whenever a key is pressed. """

        # give player key presses
        self.player_sprite.handle_key_press(key)

        # test
        if key == arcade.key.F:
            # Calculate the direction (angle) in radians
            mouse_x, mouse_y = self.mouse["cord"]
            direction = math.atan2(mouse_y - self.player_sprite.center_y, mouse_x - self.player_sprite.center_x)
            
            # Convert the direction to degrees (optional)
            direction_degrees = math.degrees(direction)
            print(direction_degrees)
            #print(self.player_sprite.move_direction)
            

    def on_key_release(self, key, modifiers):
        """Called when the user releases a key. """

        # give player key presses
        self.player_sprite.handle_key_release(key)

    def scroll_to_player(self, camera_speed):
        """
        Scroll the window to the player.

        if camera_speed is 1, the camera will immediately move to the desired position.
        Anything between 0 and 1 will have the camera move to the location with a smoother
        pan.
        """

        position = (self.player_sprite.center_x, self.player_sprite.center_y)
        p = arcade.math.lerp_2d(self.camera_sprites.position, position, CAMERA_SPEED)
        self.camera_sprites.position = p
        

    def on_resize(self, width: int, height: int):
        """
        Resize window
        Handle the user grabbing the edge and resizing the window.
        """
        super().on_resize(width, height)
        self.camera_sprites.match_window()
        self.camera_gui.match_window()
        self.shadertoy.resize((width, height))



    def on_mouse_press(self, x, y, button, key_modifiers):

        #print("click")
        self.mouse["drag"] = True
        self.mouse["buttons"].append(button)
        self.player_sprite.mouse_click(self.mouse, self.box_list, self.block_list, self.physics_engine, self.wall_list, self.storage_box, self.moving_block)
        #self.storage_box.xx(self.box_list, self.Wmouse_cord)
        

    def on_mouse_drag(self, x: int, y: int, dx: int, dy: int, buttons: int, modifiers: int) -> None:

        #print("drag")
        self.mouse_cord = (x, y)
        
        


    def on_mouse_release(self, x: int, y: int, button: int, modifiers: int) -> None:
        self.mouse["drag"] = False
        self.mouse["buttons"].clear()

    def on_mouse_motion(self, x: int, y: int, dx: int, dy: int):
        self.mouse_cord = (x, y)
        

    def on_update(self, delta_time):
        """ Movement and game logic """

        start_time = timeit.default_timer()

        # update player 
        self.player_sprite.move_player(self.physics_engine, delta_time)

        # block colision
        def player_obstacle_collision(a, b, arbiter, space, data):
            if (a is player and b is moving_wall) or \
            (b is player and a is moving_wall):
                return False  # Ignore this pair
            return True       # Process all other player-obstacle collisions
        #
        self.physics_engine.add_collision_handler(
        "player",
        "moving_wall",
        begin_handler=player_obstacle_collision,
        )

        ''' CONTROL LIGHT OF PLAYER'''
        # give light properties
        player_light_main(self)

        self.player_sprite.on_update(self.storage_box, self.physics_engine, self.block_list, self.mouse, self.box_list, self.moving_block)
        
        #self.mouse["buttons"]

         # get mouse world cord
        Wmouse_cord = get_mouse_word_cord(self.mouse_cord, self.camera_sprites)
        self.mouse["cord"] = Wmouse_cord

        # update colision engine
        self.physics_engine.step()

        # Scroll the screen to the player
        self.scroll_to_player(camera_speed=CAMERA_SPEED)

        # Save the time it took to do this.
        self.processing_time = timeit.default_timer() - start_time



        
