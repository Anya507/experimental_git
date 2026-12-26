def move_to(t,x,y):
    t.penup()
    t.goto(x,y)
    t.setheading(0)
    t.pendown()
def square(t,a,color):
    t.pencolor(color)
    t.fillcolor(color)
    t.begin_fill()
    for i in range(4):
        t.forward(a)
        t.left(90)
    t.end_fill()
def roof(t,a,color):
    t.pencolor(color)
    t.fillcolor(color)
    t.begin_fill()
    for i in range(3):
        t.forward(a)
        t.left(120)
    t.end_fill()