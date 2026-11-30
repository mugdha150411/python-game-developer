import os 
os.environ["SDL_VIDEO_WINDOW_POS"] = "50,50"
import pgzrun
import random
import time
HEIGHT=500
WIDTH=500
gamestate="begin"
galaga=Actor("galaga")
galaga.pos=(WIDTH/2,HEIGHT-60)

def draw():
    screen.fill("light blue")
    if gamestate=="begin":
        screen.draw.text("click any key to start playing!",center=(HEIGHT/2,WIDTH/2))
    elif gamestate=="game":
        galaga.draw()

def on_key_down(key):
    global gamestate
    if gamestate=="begin":
        gamestate="game"

def update():
    if gamestate=="game":
        if keyboard.left:
            galaga.x-=2
        elif keyboard.right:
            galaga.x+=2
pgzrun.go()