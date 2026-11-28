import pgzrun
import random
import time
HEIGHT=350
WIDTH=500
TITLE="Monkey and the bananas game"
score=0
gameover=False
monkey=Actor("monkey")
monkey.pos=(WIDTH/2,HEIGHT-30)
banana=Actor("banana")
banana.pos=(random.randint(20,WIDTH-20),0)
coconut=Actor("coconut")
coconut.pos=(random.randint(20,WIDTH-20),0)
def draw():
    screen.blit("bg",(0,0))
    monkey.draw()
    screen.draw.text(f"score = {score}",(10,30))
    if not gameover:
        banana.draw()
        coconut.draw()
    else:
        screen.draw.text("Your time is up!",center=(WIDTH/2,(HEIGHT/2)-15))
        screen.draw.text(f"score = {score}",center=(WIDTH/2,HEIGHT/2))
def update():
    global bananas,coconuts,gameover,score
    if keyboard.left and monkey.x>=0:
        monkey.x-=10
    elif keyboard.right and monkey.x<=WIDTH:
        monkey.x+=10
    if not gameover:
        banana.y+=2
        coconut.y+=2
        if monkey.colliderect(banana):
            score+=10
            banana.pos=(random.randint(20,WIDTH-20),0)
        if monkey.colliderect(coconut):
            score-=5
            coconut.pos=(random.randint(20,WIDTH-20),0)
        if banana.y>HEIGHT:
            banana.pos=(random.randint(20,WIDTH-20),0)
        if coconut.y>HEIGHT:
            coconut.pos=(random.randint(20,WIDTH-20),0)
def stop():
    global gameover
    gameover=True
clock.schedule(stop,20)
pgzrun.go()