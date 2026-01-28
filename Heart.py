import turtle

turtle.speed(100000)
turtle.bgcolor('orange')
turtle.pensize(5)
def func():
    for i in range(200):
        turtle.right(1)
        turtle.forward(1)
turtle.color('light blue', 'purple')
turtle.begin_fill()
turtle.left(140)
turtle.forward(111.65)
func()
turtle.left(120)
func()
turtle.forward(111.65)
turtle.end_fill()
turtle.hideturtle()
turtle.done()