import turtle
import colorsys

screen = turtle.Screen()
screen.setup(width=900, height=900)
screen.bgcolor("black")
screen.title("Advanced Neon Turtle Art")

t = turtle.Turtle()
t.speed(0)
t.width(2)
t.hideturtle()

h = 0

for i in range(500):
    color = colorsys.hsv_to_rgb(h, 1, 1)
    t.pencolor(color)

    t.forward(i * 0.8)
    t.left(59)
    t.circle(120, 60)

    h += 0.005

turtle.done()