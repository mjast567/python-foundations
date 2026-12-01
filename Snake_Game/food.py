from random import randint
from turtle import Turtle
SHAPE = "turtle"
class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.shape(SHAPE)
        self.penup()
        self.color("purple")
        self.shapesize(stretch_wid=0.5, stretch_len=0.5)
        self.speed("fastest")
        self.teleport(x=randint(-380,380), y=randint(-280,280))
        self.refresh()
    def refresh(self):
        self.teleport(x=randint(-380,380), y=randint(-280,280))