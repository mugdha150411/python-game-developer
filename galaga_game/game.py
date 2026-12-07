import os 
os.environ["SDL_VIDEO_WINDOW_POS"] = "50,50"
import pgzrun
import random
import time
HEIGHT=650
WIDTH=800
direction=1
msg=""
gamestate="begin"
galaga=Actor("galaga")
galaga.pos=(WIDTH/2,HEIGHT-60)
bullets=[]
bugs=[]
y=30
for i in range(4):
    row=[]
    x=30
    for j in range(4):
        bug=Actor("bug")
        bug.y=y
        bug.x=x
        row.append(bug)
        x+=70

    bugs.append(row)
    y+=50
print(bugs)

def draw():
    screen.fill("light blue")
    if gamestate=="begin":
        screen.draw.text("click any key to start playing!",center=(WIDTH/2,HEIGHT/2))
    elif gamestate=="game":
        galaga.draw()
        for bullet in bullets:
            bullet.draw()
        for row in bugs:
            for bug in row:
                bug.draw()
    else:
        screen.draw.text(msg,center=(WIDTH/2,HEIGHT/2))
        screen.draw.text("press the R key to restart")

def on_key_down(key):
    global gamestate
    if gamestate=="begin":
        gamestate="game"
    if key==keys.UP:
        bullet=Actor("bullet")
        bullet.pos=galaga.midtop
        bullets.append(bullet)
    if gamestate=="end":
        if key==keys.R:
            gamestate="begin"

def update():
    movedown=False
    global direction,msg,gamestate
    if gamestate=="game":
        if keyboard.left and galaga.x>0:
            galaga.x-=2
        
        elif keyboard.right and galaga.x<WIDTH:
            galaga.x+=2

        for bullet in bullets:
            bullet.y-=4
            if bullet.y<0:
                bullets.remove(bullet)
        if any(bugs):
            if bugs[0][-1].x>=WIDTH or bugs[0][0].x<=0:
                movedown=True
                direction*=-1

            for row in bugs:
                for bug in row:
                    bug.x=bug.x+2 * direction
                    if movedown:
                        bug.y+=50

            for row in range(len(bugs)):
                for bug in bugs[row]:
                    for bullet in bullets:
                        if bullet.colliderect(bug):
                            bugs[row].remove(bug)
                            bullets.remove(bullet)
                            sounds.eep.play()

            for row in bugs:
                for bug in row:
                    if bug.colliderect(galaga):
                        gamestate="end"
                        msg="you have lost the game! "
        else:
            gamestate="end"
            msg="you have won the game! "
pgzrun.go()