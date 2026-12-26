from turtle import Turtle, Screen
t=Turtle() 

s=Screen()
s.setup(400,400)
s.bgcolor('pink')
a=40
t.hideturtle()
def move_to(x,y):
    t.penup()
    t.goto(x,y)
    t.setheading(0)
    t.pendown()
def square(a1=a,color='blue'):
    t.pencolor(color)
    t.fillcolor(color)
    t.begin_fill()
    for i in range(4):
        t.forward(a1)
        t.left(90)
    t.end_fill()
def roof(a1=a,color='green'):
    t.pencolor(color)
    t.fillcolor(color)
    t.begin_fill()
    for i in range(3):
        t.forward(a1)
        t.left(120)
    t.end_fill()


s.exitonclick()