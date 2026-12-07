import pgzrun
import random
import time
WIDTH=500
HEIGHT=500
score=0
GAMEOVER=False
n=10
moles=[]
for i in range(n):
    mole=Actor("mole")
    mole.x=(random.randint(20,WIDTH))
    mole.y=(random.randint(20,HEIGHT))
    moles.append(mole)
def draw():
    screen.fill("dark green")
    screen.draw.text(f"score = {score}",(10,30))
    if not GAMEOVER:
        mole.draw()
    else:
        screen.draw.text("Your time is up!",center=(WIDTH/2,(HEIGHT/2)-15))
        screen.draw.text(f"score = {score}",center=(WIDTH/2,HEIGHT/2))
def on_mouse_down(pos):
    if moles[mole].collidepoint(pos):
        moles.remove(mole)
        score+=10
def stop():
    global gameover
    GAMEOVER=True
    clock.schedule(stop,20)
pgzrun.go()