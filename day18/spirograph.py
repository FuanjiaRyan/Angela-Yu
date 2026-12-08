import turtle
from turtle import Turtle, Screen
import random

# Set up the screen
screen = Screen()
screen.title("Spirograph")
screen.bgcolor("black")

# Create Turtle
pen = Turtle()
turtle.colormode(255)
pen.speed("fastest")
pen.pensize(2)

# Generate random RGB colours
def random_color():
    r = random.randint(0, 255)
    g = random.randint(0, 255)
    b = random.randint(0, 255)
    return (r, g, b)

# Draw the spirograph
def draw_spirograph(size_of_gap):
    for angle in range(0, 360, size_of_gap):

        # Choose a random colour
        pen.color(random_color())

        # Draw a circle
        pen.circle(100)

        # Change the turtle's heading
        pen.setheading(pen.heading() + size_of_gap)

# Call the function
draw_spirograph(10)
pen.hideturtle()
turtle.done()

