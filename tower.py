from ursina import *
import math
import random

class Tower(Entity):
    def __init__(self):
        super().__init__()

        # Center pillar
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

                block = Entity(
                    parent=ring,
                    model="cube",
                    color=color.orange,
                    position=(x, 0, z),
                    scale=(0.8, 0.3, 1.2),
                    collider="box"
                )

                block.rotation_y = -i * 30

                # Save every platform block
                self.platforms.append(block)