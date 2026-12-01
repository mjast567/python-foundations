###This code will not work in repl.it as there is no access to the colorgram package here.###
##We talk about this in the video tutorials##
import turtle as t
import colorgram
import random

t.colormode(255)
rgb_colors = []
colors = colorgram.extract('image.jpg', 30)
for color in colors:
    r = color.rgb.r
    g = color.rgb.g
    b = color.rgb.b
    new_colour = (r, g, b)
    rgb_colors.append(new_colour)
del rgb_colors[0:2]

painter_tim = t.Turtle()
painter_tim.speed("fastest")
painter_tim.pensize(20)
painter_tim.shape("circle")

y = -325
for _ in range(10):
    x = -325
    for _ in range(10):
        painter_tim.teleport(x, y)
        painter_tim.dot(random.choice(rgb_colors))
        x+=70
    y=y+70
painter_tim.dot(random.choice(rgb_colors))
painter_tim.hideturtle()













screen = t.Screen()
screen.screensize(750,750)
screen.exitonclick()