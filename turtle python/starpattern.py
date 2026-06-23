import turtle
import colorsys

screen = turtle.Screen()
screen.bgcolor("black")

star = turtle.Turtle()
star.speed(0)
star.width(2)

h = 0

for i in range(250):
    c = colorsys.hsv_to_rgb(h, 1, 1)
    star.pencolor(c)

    star.forward(i * 2)
    star.right(144)

    h += 0.01

turtle.done()