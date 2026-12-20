import arcade
from pathlib import Path

assets_path = Path(__file__).parent.parent.resolve() / Path("resorces/textures")
arcade.resources.add_resource_handle("assets", assets_path) 
#/home/misery/Work/Python/arcade/test_project/resorces/textures/test_texture.png

class Wall(arcade.Sprite):
    def __init__(self, x, y, scale=1):
        super().__init__(":assets:red_stone_1.png", scale, x, y)

        self.weight = 1
        #self.value = 1
        self.stability = 1
        self.toughness = 1
        self.destruction = 1

    def crumble(self, physics_engine, rock_list):
        self.remove_from_sprite_lists()

        crumble_count = 4
        x = self.center_x
        y = self.center_y
        for i in range(crumble_count):
            print(i)
            if i == 0:
                new_x = x - 2.5
                new_y = y - 2.5
            if i == 1:
                new_x = x + 2.5
                new_y = y - 2.5
            if i == 2:
                new_x = x - 2.5
                new_y = y + 2.5
            if i == 3:
                new_x = x + 2.5
                new_y = y + 2.5
            rock = Rock(new_x, new_y, friction=0.8, mass=0.2)
            physics_engine.add_sprite(rock, rock.mass, rock.friction, rock.elasticity, moment_of_inertia=arcade.PymunkPhysicsEngine.MOMENT_INF)
            rock_list.append(rock)

class Rock(arcade.Sprite):
    def __init__(self, x, y, scale=1, mass=None, friction=None, elasticity=None):
        super().__init__(":assets:red_rock_1.png", scale, x, y)

        self.mass = mass
        self.value = 1
        self.friction = friction
        self.elasticity = elasticity

    def x():
        pass

