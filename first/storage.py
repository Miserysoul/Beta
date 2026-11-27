import arcade

class Storage_box(arcade.Sprite):
    def __init__(self):

        storage_texture = arcade.make_soft_square_texture(50, arcade.color.BLUE)
        super().__init__(storage_texture, scale=1)

        self.storage = []

    def on_update(self):
        x()
        

    def x(self, block_list, physics_engine):
        sprite_list = arcade.check_for_collision_with_list(self, block_list)
        if sprite_list:
            sprite = sprite_list[0]
            print(sprite)
            sprite.visible = not sprite.visible 
            #physics_engine.remove_sprite(sprite)
            self.storage.append(sprite)
        else:
            print("no object found")


    def xx(self, box_list, mouse_cord):
        sprite_list = arcade.get_sprites_at_point(mouse_cord, box_list)
        if sprite_list:
            sprite = sprite_list[0]
            if sprite == self:
                print("works")
                print(sprite_list)
                print(self.storage.pop(0))