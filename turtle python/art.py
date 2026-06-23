import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")

pen = turtle.Turtle()
pen.speed(0)
pen.width(2)
pen.hideturtle()

h = 0

for i in range(720):
    c = colorsys.hsv_to_rgb(h, 1, 1)
    pen.pencolor(c)

    pen.circle(180)
    pen.left(181)

    h += 0.002

turtle.done()