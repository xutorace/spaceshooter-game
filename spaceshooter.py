import pgzrun
import random
WIDTH = 1200
HEIGHT = 600

spaceship = Actor("spaceship")
spaceship.pos=(600,430)
alien = Actor("alien")
bullet = []
enemies = []
enemies.append(alien)
score = 0
def displayscore():
    screen.draw.text(str(score),(0,0))

def draw():
    spaceship.draw()
    for i in enemies:
        i.draw()
    displayscore()



    
    
    
pgzrun.go()