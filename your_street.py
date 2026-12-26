from turtle_city import house,s 

a=int(input('введи кол-во домов: '))
for i in range(a):
    enter=int(input('введи 1, ecли хочешь стандартные дома: '))
    if enter==1:
        x=int(input('введи кординату x: '))
        y=int(input('введи кординату y: '))
        house(x,y)
    else:
        x=int(input('введи кординату x: '))
        y=int(input('введи кординату y: '))
        size_house=int(input('введи размер дома: '))
        size_window=int(input('введи размер окна: '))
        r=int(input('введи расстояние между окном и стеной: '))
        house_color=input('введи цвет дома: ')
        window_color=input('введи цвет окна: ')
        roof_color=input('введи цвет крыши: ')
        house(x,y,size_house,size_window,r,house_color,window_color,roof_color)
s.exitonclick()