from ursina import *

class Player(Entity):
    def __init__(self):
        super().__init__(
            model='sphere',
            color=color.red,
            scale=0.8,
            position=(0, 5, 0),
            collider='sphere'
        )

        self.velocity = 0
        self.gravity = 18
        self.radius = 0.4

    def update(self):

        # Gravity
        self.velocity -= self.gravity * time.dt

        next_y = self.y + self.velocity * time.dt

        # Simple collision with platform height
        if next_y <= 0.55:
            next_y = 0.55
            self.velocity = 0

        self.y = next_y