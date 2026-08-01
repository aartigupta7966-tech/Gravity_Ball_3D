from ursina import *
import random

class Player(Entity):
    def __init__(self):
        super().__init__(
            model="sphere",
            color=color.cyan,
            scale=0.8,
            position=(0, 5, -3),
            collider="sphere"
        )

        self.velocity = 0
        self.gravity = 18
        self.is_dead = False
        self.has_won = False
        
        # Load Sounds
        self.bounce_sound = Audio('assets/bounce.wav', autoplay=False, volume=0.5)
        self.death_sound = Audio('assets/game_over.wav', autoplay=False)

    def spawn_particles(self, pos):
        for _ in range(8):
            particle = Entity(
                model="cube",
                color=color.white,
                scale=random.uniform(0.1, 0.2),
                position=pos + Vec3(random.uniform(-0.3, 0.3), random.uniform(0.1, 0.5), random.uniform(-0.3, 0.3))
            )
            # Simple physics for particle: explode outwards and shrink
            target_pos = particle.position + Vec3(random.uniform(-1.5, 1.5), random.uniform(-0.5, 1.5), random.uniform(-1.5, 1.5))
            particle.animate_position(target_pos, duration=0.4, curve=curve.out_expo)
            particle.animate_scale(0, duration=0.4)
            destroy(particle, delay=0.4)

    def update(self):
        if self.is_dead or self.has_won:
            return

        self.velocity -= self.gravity * time.dt
        
        # Cap the falling speed to a 'normal' maximum velocity
        if self.velocity < -15:
            self.velocity = -15
            
        self.y += self.velocity * time.dt

        # Collision detection (Raycast downwards)
        # Increase raycast distance based on velocity to prevent passing through solid objects at high speeds
        ray_dist = 0.5
        if self.velocity < 0:
            ray_dist += abs(self.velocity * time.dt)
            
        hit_info = raycast(self.world_position, self.down, distance=ray_dist, ignore=(self,))

        if hit_info.hit:
            hit_entity = hit_info.entity
            
            if hasattr(hit_entity, 'is_danger') and hit_entity.is_danger:
                self.is_dead = True
                self.color = color.black
                self.death_sound.play()
            elif hasattr(hit_entity, 'is_win') and hit_entity.is_win:
                self.has_won = True
            else:
                # Normal Bounce
                if self.velocity < 0: # Only play sound/particles if falling down
                    self.bounce_sound.play()
                    self.spawn_particles(hit_info.world_point)
                    
                self.velocity = 8  # Bounce strength
                self.y = hit_info.world_point.y + 0.4  # Place player exactly on top of the surface

        # Respawn if the player falls off the bottom of the tower
        if self.y < -40:
            self.is_dead = True