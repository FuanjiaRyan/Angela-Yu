import turtle
from turtle import Turtle, Screen
import random

# Set up the screen
screen = Screen()
screen.title("Random Walk")
screen.bgcolor("black")

# Create Turtle
pen = Turtle()
pen.speed(0)
pen.pensize(10)

# Different color palettes
color_pallets = [
    ["red", "orange", "yellow", "pink"],
    ["blue", "cyan", "purple", "white"],
    ["green", "lime", "turquoise", "yellow"],
    ["magenta", "red", "orange", "purple"],
    ["gold", "white", "cyan", "blue"]
]

# Select a random palette
color = random.choice(color_pallets)

# Possible movement directions
directions = [0, 90, 180, 270]

# Random walk
for step in range(20):
    # Pick a random colour
    pen.color(random.choice(color))

    # Pick a random direction
    pen.setheading(random.choice(directions))

    # Move forward
    pen.forward(30)

# Finish
pen.hideturtle()
turtle.done()