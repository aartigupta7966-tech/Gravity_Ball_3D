from ursina import *
from tower import Tower
from player import Player

app = Ursina()

window.title = "Gravity Ball 3D"

tower = Tower()
player = Player()

EditorCamera()

def update():

    if held_keys['a']:
        tower.rotation_y += 100 * time.dt

    if held_keys['d']:
        tower.rotation_y -= 100 * time.dt

    player.update()

app.run()