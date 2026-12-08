import turtle
from turtle import Turtle, Screen
import random

screen = Screen()
screen.title("Overlapping shapes")

pen = turtle.Turtle()
pen.speed(3)
pen.pensize(2)

shapes = [
    ("Triangle", 3),
    ("Square", 4),
    ("Pentagon", 5),
    ("Hexagon", 6),
    ("Heptagon", 7),
    ("Octagon", 8),
    ("Nonagon", 9),
    ("Decagon", 10)
]

def draw_shape(name, sides):
    color = random.choice(["red", "blue", "green", "orange", "purple", "pink", "cyan", "magenta"])
    pen.color(color)
    angle = 360 / sides
    for i in range(sides):
        pen.forward(100)
        pen.right(angle)

    print(f"{name} drawn in {color}")

for name, sides in shapes:
    pen.penup()
    pen.goto(0, 0)
    pen.setheading(0)
    pen.pendown()

    draw_shape(name, sides)

pen.hideturtle()
turtle.done()
