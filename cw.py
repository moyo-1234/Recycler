import pgzrun
import random

WIDTH = 1000
HEIGHT = 800
Gameover = 0
objects = ["bag","battery","bottle","chips","paper"]
def arrange_objects():
    Act = []
    Apos = [100,300,500,700,900]
    random.shuffle(objects)
    for i in range(len(objects)):
        obj = Actor(objects[i]+"img")
        obj.x = Apos[i]
        obj.y = 0
        Act.append(obj)
    return Act
items = arrange_objects()
def draw():
    screen.blit("bg",(0,0))
    if Gameover==1:
        screen.draw.text("GAME OVER",fontsize = 55,color = "red",center = (500,400))
    else:
        for i in items:
            i.draw()   

def update():
    if Gameover == 0:
        for i in items:
            i.y = i.y + 3

def on_mouse_down(pos):
    for i in items:
        if i.collidepoint(pos):
            if "paper" in i.image:
                screen.draw.text("YOU WIN",fontsize = 55,color = "red",center = (500,400))
            else:
                Gameover = Gameover + 1






pgzrun.go()