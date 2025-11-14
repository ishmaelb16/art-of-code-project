from MyFunctions import *
from random import randint
bob.speed(0)
turtle.tracer(0)
bob.width(1)
bob.color("green")
turtle.colormode(255)
turtle.bgcolor("black")

for times in range(200):
    c=(29,times,10)
    polygon(1,1+times,c)
    bob.left(90)

x = randint(-400, 400)
y = randint(-400, 400)
jump(199,200)


for times in range(200):
    c=(29,times,10)
    polygon(1,1+times,c)
    bob.left(90)

jump(-201,200)

for times in range(200):
    c=(29,times,10)
    polygon(1,1+times,c)
    bob.left(90)

jump(0,200)

for times in range(200):
    c=(29,times,10)
    polygon(1,1+times,c)
    bob.left(90)

jump(-201,0)

for times in range(200):
    c=(29,times,10)
    polygon(1,1+times,c)
    bob.left(90)

jump(199,0)

for times in range(200):
    c=(29,times,10)
    polygon(1,1+times,c)
    bob.left(90)

squares(199,-200)

squares(-2,-200)

squares(-203,-200)

squares(-400,-200)

squares(-400,0)

squares(-400,200)

squares(398,-200)

squares(398,0)

squares(398,200)

squares(398,400)

squares(-400,400)

squares(0,400)
squares(-201,400)
squares(199,400)
squares(398,-400)
squares(0,-400)
squares(199,-400)
squares(-201,-400)
squares(-402,-400)


