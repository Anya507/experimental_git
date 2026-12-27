from turtle import Turtle, Screen 
from turtle_house import square ,roof,move_to

t=Turtle()
s=Screen()
s.setup(800,600)
t.speed(9)
s.bgcolor('#7c85b6')
a=40
t.hideturtle()

def house(x=0,y=0,house_color='#7cb6b2',window_color='#d9bfd8',roof_color='#91b67c',size_house=40,size_window=10,r=15):
    move_to(t,x,y)
    square(t,size_house,house_color)
    move_to(t,x+r,y+r)
    square(t,size_window,window_color)
    move_to(t,x,y+size_house)
    roof(t,size_house,roof_color)

if __name__ == '__main__':
    s.exitonclick()

