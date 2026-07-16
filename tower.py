from ursina import *
import math


class Tower(Entity):
    def __init__(self):
        super().__init__()

        # Center pillar
        self.pillar = Entity(
            parent=self,
            model='cube',
            color=color.gray,
            scale=(0.6, 20, 0.6),
            position=(0, -10, 0)
        )

        # Store all platforms
        self.platforms = []

        radius = 3
        height = 0

        # Create 20 levels
        for level in range(20):

            # Create platforms around the pillar
            for angle in range(0, 360, 30):

                # Leave one gap on each level
                if angle == (level * 30) % 360:
                    continue

                x = math.cos(math.radians(angle)) * radius
                z = math.sin(math.radians(angle)) * radius

                block = Entity(
                    parent=self,
                    model='cube',
                    color=color.orange,
                    scale=(0.8, 0.3, 1.2),
                    position=(x, height, z),
                    collider='box'
                )

                # Rotate the platform toward the center
                block.look_at(Vec3(0, height, 0))

                self.platforms.append(block)

            height -= 1