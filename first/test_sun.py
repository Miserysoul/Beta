import arcade
from arcade.experimental import Shadertoy


class TerrainWindow(arcade.Window):
    def __init__(self):
        super().__init__(960, 540, "Sunlit Block Terrain", resizable=False)

        with open("first/terrain.glsl", encoding="utf-8") as shader_file:
            shader_source = shader_file.read()

        self.shader = Shadertoy(
            size=self.get_size(),
            main_source=shader_source,
        )

    def on_draw(self):
        self.clear()
        self.shader.render(time=self.time)


if __name__ == "__main__":
    TerrainWindow()
    arcade.run()
