from ursina import *
from tower import Tower
from player import Player
import os

app = Ursina()

window.title = "Gravity Ball 3D"
window.color = color.rgb(20, 25, 35) # Sleek dark mode background

# Global game state variables
score = 0
high_score = 0
level_number = 1
tower = None
player = None
game_state = "menu" 

if os.path.exists("highscore.txt"):
    with open("highscore.txt", "r") as f:
        try:
            high_score = int(f.read().strip())
        except:
            pass

def save_high_score():
    global score, high_score
    if score > high_score:
        high_score = score
        with open("highscore.txt", "w") as f:
            f.write(str(high_score))

# ================= UI ENHANCEMENTS =================

# In-Game HUD
score_text = Text(text="Score: 0", position=(-0.85, 0.45), scale=2, color=color.white, enabled=False)
level_text = Text(text="Level: 1", position=(0.65, 0.45), scale=2, color=color.orange, enabled=False)

# Main Menu
menu_screen = Entity(enabled=True, parent=camera.ui)
title_text = Text(text="GRAVITY BALL 3D", parent=menu_screen, y=0.3, origin=(0,0), scale=5, color=color.cyan)
# Pulsating animation for title
title_text.animate_scale(5.3, duration=1, loop=True, curve=curve.in_out_sine)

menu_highscore_text = Text(text=f"BEST SCORE: {high_score}", parent=menu_screen, y=0.15, origin=(0,0), scale=2, color=color.yellow)
play_btn = Button(text="P L A Y", parent=menu_screen, y=-0.1, scale=(0.4, 0.12), color=color.rgba(0, 150, 255, 200), text_color=color.white)
play_btn.text_entity.scale = 1.5

# Game Over Screen
game_over_screen = Entity(enabled=False, parent=camera.ui)
Text(text="GAME OVER", parent=game_over_screen, y=0.2, origin=(0,0), scale=6, color=color.red)
game_over_score_text = Text(text="Score: 0\nBest: 0", parent=game_over_screen, y=0, origin=(0,0), scale=2.5, color=color.white)
restart_btn = Button(text="RETRY", parent=game_over_screen, y=-0.25, scale=(0.4, 0.12), color=color.rgba(255, 50, 50, 200), text_color=color.white)
restart_btn.text_entity.scale = 1.5

# Win Screen
win_screen = Entity(enabled=False, parent=camera.ui)
win_title = Text(text="LEVEL COMPLETE!", parent=win_screen, y=0.2, origin=(0,0), scale=5, color=color.green)
win_title.animate_scale(5.5, duration=0.5, loop=True, curve=curve.in_out_sine)
next_level_btn = Button(text="NEXT LEVEL", parent=win_screen, y=-0.15, scale=(0.4, 0.12), color=color.rgba(50, 255, 100, 200), text_color=color.black)
next_level_btn.text_entity.scale = 1.5

def clear_game():
    global tower, player
    if tower:
        destroy(tower)
    if player:
        destroy(player)

def start_game(reset_score=False):
    global tower, player, score, level_number, game_state
    
    if reset_score:
        score = 0
        level_number = 1
        
    score_text.text = f"Score: {score}"
    level_text.text = f"Level: {level_number}"
    
    clear_game()
        
    tower = Tower()
    player = Player()
    
    menu_screen.enabled = False
    game_over_screen.enabled = False
    win_screen.enabled = False
    score_text.enabled = True
    level_text.enabled = True
    
    camera.position = (0, 8, -15)
    camera.rotation_x = 20
    
    game_state = "playing"

play_btn.on_click = lambda: start_game(reset_score=True)
restart_btn.on_click = lambda: start_game(reset_score=True)

def next_level():
    global level_number
    level_number += 1
    start_game(reset_score=False)

next_level_btn.on_click = next_level

def show_game_over():
    global game_state
    game_state = "game_over"
    save_high_score()
    game_over_score_text.text = f"Score: {score}\nBest: {high_score}"
    menu_highscore_text.text = f"BEST SCORE: {high_score}"
    game_over_screen.enabled = True
    score_text.enabled = False
    level_text.enabled = False

def show_win():
    global game_state
    game_state = "win"
    win_screen.enabled = True
    score_text.enabled = False
    level_text.enabled = False

def update():
    global score, game_state
    
    if game_state == "menu":
        # Cinematic slow rotation of the tower in the background
        if tower:
            tower.rotation_y += 20 * time.dt
        if player:
            player.enabled = False
        return
    elif game_state != "playing":
        if player:
            player.enabled = False
        return
    else:
        if player:
            player.enabled = True

    if player.is_dead:
        show_game_over()
        return
        
    if player.has_won:
        show_win()
        return

    # Controls
    if held_keys["a"]:
        tower.rotation_y += 120 * time.dt
    if held_keys["d"]:
        tower.rotation_y -= 120 * time.dt
        
    if mouse.left:
        tower.rotation_y += mouse.velocity[0] * 10000 * time.dt

    # Camera follows player smoothly, but only downwards!
    target_camera_y = player.y + 3
    if target_camera_y < camera.y:
        camera.y = lerp(camera.y, target_camera_y, 4 * time.dt)
    
    current_depth = int(max(0, -player.y / 2))
    if current_depth > score:
        score = current_depth
        score_text.text = f"Score: {score}"
        # Pop animation for score
        score_text.animate_scale(2.5, duration=0.1)
        invoke(score_text.animate_scale, 2, duration=0.1, delay=0.1)

# Setup initial background behind menu
clear_game()
tower = Tower()
player = Player()
player.enabled = False

app.run()
