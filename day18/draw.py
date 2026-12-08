import turtle
from turtle import Turtle, Screen
import random

# Set up the screen
screen = Screen()
screen.title("Random Walk")
screen.bgcolor("black")

# Create Turtle
pen = Turtle()
turtle.colormode(255)
pen.speed("fastest")
pen.pensize(10)

# Different color palettes
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    random_color = (r, g, b)
    return random_color

# Select a random palette
color = random.choice(random_color())

# Possible movement directions
directions = [0, 90, 180, 270]

# Random walk
for step in range(200):
    # Pick a random colour
    pen.color(random_color())

    # Pick a random direction
    pen.setheading(random.choice(directions))

    # Move forward
    pen.forward(30)

# Finish
pen.hideturtle()
turtle.done()