from ursina import *
from tower import Tower
from player import Player

app = Ursina()

window.title = "Gravity Ball 3D"
window.color = color.rgb(240, 240, 240)

tower = Tower()
player = Player()

camera.position = (0, 8, -15)
camera.rotation_x = 20


def update():

    if held_keys["a"]:
        tower.rotation_y += 120 * time.dt

    if held_keys["d"]:
        tower.rotation_y -= 120 * time.dt

    player.update()

    camera.y = lerp(camera.y, player.y + 3, 4 * time.dt)


app.run()