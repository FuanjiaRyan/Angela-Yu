import turtle
from turtle import Turtle

ryan = Turtle()

dash_lenght = 10
gap_lenght = 10
num_dashes = 9

for _ in range(num_dashes):
    ryan.pendown()
    ryan.forward(dash_lenght)
    ryan.penup()
    ryan.forward(gap_lenght)
turtle.done()