from ursina import *


class Player(Entity):
    def __init__(self):
        super().__init__(
            model='sphere',
            color=color.azure,
            position=(0, 5, 0),
            scale=0.8
        )

        self.velocity = 0
        self.gravity = 20

    def update(self):
        # Apply gravity
        self.velocity -= self.gravity * time.dt
        self.y += self.velocity * time.dt

        # Temporary ground so the ball doesn't disappear
        if self.y < -15:
            self.y = 5
            self.velocity = 0