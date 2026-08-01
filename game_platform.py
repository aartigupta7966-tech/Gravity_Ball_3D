from ursina import *

class Platform(Entity):
    def __init__(self, **kwargs):
        super().__init__(
            model="cube",
            color=color.orange,
            scale=(0.8, 0.3, 1.2),
            collider="box",
            **kwargs
        )

        self.is_breakable = False
        self.is_danger = False

    def set_danger(self):
        self.is_danger = True
        self.color = color.red