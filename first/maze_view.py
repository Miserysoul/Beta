import arcade
from cave_constance import *
from player import Player

class GameView(arcade.View):
    """
    Main application class.
    """

    def __init__(self):
        super().__init__()

        self.grid = None
        self.wall_list = None
        self.player_list = None
        self.player_sprite = None
        self.draw_time = 0
        self.processing_time = 0

        # physic engin advanced
        self.physics_engine = arcade.PymunkPhysicsEngine()

        self.sprite_count_text = None
        self.draw_time_text = None
        self.processing_time_text = None

        # Create the cameras. One for the GUI, one for the sprites.
        # We scroll the 'sprite world' but not the GUI.
        self.camera_sprites = arcade.Camera2D()
        self.camera_gui = arcade.Camera2D()

        self.window.background_color = arcade.color.BLACK

    def setup(self):
        self.wall_list = arcade.SpriteList(use_spatial_hash=True)
        self.player_list = arcade.SpriteList()

        # Create cave system using a 2D grid
        self.grid = create_grid(GRID_WIDTH, GRID_HEIGHT)
        initialize_grid(self.grid)
        for step in range(NUMBER_OF_STEPS):
            self.grid = do_simulation_step(self.grid)

        texture = arcade.load_texture(":resources:images/tiles/grassCenter.png")
        # Create sprites based on 2D grid
        # Each grid location is a sprite.
        for row in range(GRID_HEIGHT):
            for column in range(GRID_WIDTH):
                print(f"after: row {row}, colum {column}, {self.grid[row][column]}")
                if self.grid[row][column] == 1:
                    wall = arcade.Sprite(texture, scale=SPRITE_SCALING)
                    wall.center_x = column * SPRITE_SIZE + SPRITE_SIZE / 2
                    wall.center_y = row * SPRITE_SIZE + SPRITE_SIZE / 2
                    self.wall_list.append(wall)

                # spawn platform
                if self.grid[row][column] == 2:
                    platform_tex = arcade.load_texture(":resources:/images/tiles/brickGrey.png")
                    platform = arcade.Sprite(platform_tex, scale=SPRITE_SCALING)
                    platform.center_x = column * SPRITE_SIZE + SPRITE_SIZE / 2
                    platform.center_y = row * SPRITE_SIZE + SPRITE_SIZE / 2
                    self.wall_list.append(platform) 

        # Set up the player
        self.player_sprite = Player()
        self.player_list.append(self.player_sprite)

        # postion Player
        self.player_sprite.position = (max_x - 50, max_y + 50)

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
        self.physics_engine.add_sprite(self.player_sprite, mass=1, damping=0.99, friction=0.5, moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)
        # add walls
        self.physics_engine.add_sprite_list(self.wall_list, body_type=2)

        # camera
        self.scroll_to_player(1.0)

    def on_draw(self):
        """ Render the screen. """

        # Start timing how long this takes
        draw_start_time = timeit.default_timer()

        # This command should happen before we start drawing. It will clear
        # the screen to the background color, and erase what we drew last frame.
        self.clear()

        # Select the camera we'll use to draw all our sprites
        self.camera_sprites.use()

        # Draw the sprites
        self.wall_list.draw(pixelated=True)
        self.player_list.draw()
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
            print("move player")
            self.physics_engine.apply_force(self.player_sprite, force=(200, 0))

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
        self.camera_sprites.position = arcade.math.lerp_2d(
            self.camera_sprites.position,
            position,
            camera_speed,
        )

    def on_resize(self, width: int, height: int):
        """
        Resize window
        Handle the user grabbing the edge and resizing the window.
        """
        super().on_resize(width, height)
        self.camera_sprites.match_window()
        self.camera_gui.match_window()

    def on_update(self, delta_time):
        """ Movement and game logic """

        start_time = timeit.default_timer()

        # update player 
        self.player_sprite.move_player(self.physics_engine, delta_time)

        # self.player_sprite.corner_skip(self.wall_list)

        # update colision engine
        self.physics_engine.step()

        # Scroll the screen to the player
        self.scroll_to_player(camera_speed=CAMERA_SPEED)

        # Save the time it took to do this.
        self.processing_time = timeit.default_timer() - start_time

        
