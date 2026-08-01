from ursina import *
from game_platform import Platform
import math
import random


class Tower(Entity):
    def __init__(self):
        super().__init__()

        Entity(
            parent=self,
            model="cube",
            color=color.dark_gray,
            scale=(0.8, 30, 0.8),
            position=(0, -15, 0)
        )

        self.platforms = []

        radius = 3
        level_gap = 2

        for level in range(15):

            ring = Entity(
                parent=self,
                y=-level * level_gap,
                rotation_y=random.randint(0, 360)
            )

            gap = random.randint(0, 11)

            for i in range(12):

                if i == gap:
                    continue

                angle = math.radians(i * 30)

                x = math.cos(angle) * radius
                z = math.sin(angle) * radius

                block = Platform(
                    parent=ring,
                    position=(x, 0, z)
                )

                block.rotation_y = -i * 30

                # 20% chance to be a danger block (but not on the first level)
                if level > 0 and random.random() < 0.2:
                    block.set_danger()

                self.platforms.append(block)

        # Add a win platform at the bottom
        win_platform = Entity(
            parent=self,
            model="cube",
            color=color.green,
            scale=(radius * 2 + 1, 0.5, radius * 2 + 1),
            position=(0, -15 * level_gap, 0),
            collider="box"
        )
        win_platform.is_win = True