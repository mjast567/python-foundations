COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
from turtle import Turtle
from random import *
class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.penup()
        self.setheading(180)
        self.shapesize(stretch_wid=1,stretch_len=2)
        self.spawn()
    def spawn(self):
        self.random_height = randint(-200, 320)
        self.goto(300, self.random_height)
        self.color(
            randint(0, 255),
            randint(0, 255),
            randint(0, 255)
        )
    def move(self):
        self.forward(STARTING_MOVE_DISTANCE)
