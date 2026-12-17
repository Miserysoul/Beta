import arcade


class Storage_box(arcade.Sprite):
    def __init__(self):

        storage_texture = arcade.make_soft_square_texture(40, arcade.color.BLUE)
        super().__init__(storage_texture, scale=1)

        self.storage = []

    def x(self):
        x
        

    