from turtle import Turtle as t, Turtle, Screen
import random as r
from unittest import skip
screen = Screen()
screen.colormode(255)
screen.bgcolor(229,248,229)
width = 1600
height = 900
margin_x = 140
margin_y = 50
screen.setup(width=width, height=height)

def random_color():
    R = r.randint(0,255)
    G = r.randint(0,255)
    B = r.randint(0,255)
    random_color = (R,G,B)
    return random_color
def get_turtle_names():
    user_names = []
    number_of_turtles = int(screen.textinput("Liczba Żółwi","Liczba Żółwi"))
    for i in range (number_of_turtles):
        name = screen.textinput(f"Żółw_{i+1}", "Nazwa Gracza")
        if name != None:
            user_names.append(name)
    writer = Turtle()
    writer.hideturtle()
    writer.penup()
    x = width / 2 - margin_x
    y = height / 2 - margin_y
    spacing = height / len(user_names)
    for name in user_names:
        writer.goto(x=x,y=y )
        writer.write(name, font=("Arial", 20, "bold"))
        y-=spacing
    return user_names
def create_turtles(names):
    return [Turtle("turtle") for name in names]
def start_line(turtles):
    x = width / 2 - margin_x
    y = height / 2 - margin_y
    spacing = height / len(turtles)
    for turtle in turtles:
        turtle.color(random_color())
        turtle.penup()
        turtle.goto(-x,y)
        turtle.speed(0)
        y -= spacing
def run(turtles,names):

    results = []
    results_table = {}
    is_race_on = True
    writer = Turtle()

    while is_race_on:
        for turtle in turtles:
            if turtle.xcor() > width/2-200:
                is_race_on = False
            else:
                rand_distance = r.randint(0, 15)
                turtle.forward(rand_distance)

    results_table = {
        name: turtle.xcor()
        for name, turtle in zip(names, turtles)
    }
    y = height / 2 - margin_y
    spacing = 30
    sorted_results = sorted(results_table.items(), key=lambda item: item[1], reverse=True)

    for place, (name, score) in enumerate(sorted_results, start=1):
        writer.speed(0)
        writer.hideturtle()
        writer.penup()
        writer.teleport(-70,y)
        writer.write(f"{place}. miejsce - {name}", font=("Arial", 20, "bold"))
        y -= spacing
def print_finished_line():
    writer_2 = Turtle()
    writer_2.hideturtle()
    writer_2.penup()
    writer_2.goto(width / 2 - 240, -440)
    writer_2.write(f"Finish", font=("Arial", 20, "bold"))
    writer_2.color(255, 0, 0)
    writer_2.goto(width / 2 - 200, -400)
    writer_2.pendown()
    writer_2.pensize(10)
    writer_2.goto(width / 2 - 200, 420)

names = get_turtle_names()
print_finished_line()
turtles = create_turtles(names)
start_line(turtles)
run(turtles,names)
screen.exitonclick()
