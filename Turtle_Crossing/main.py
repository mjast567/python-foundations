import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.colormode(255)
screen.setup(width=600, height=600)
screen.tracer(0)
cars = []
for _ in range(10):
    car = CarManager()
    cars.append(car)
game_is_on = True

while game_is_on:
    time.sleep(0.1)
    screen.update()
    for car in cars:
        car.move()
        if car.xcor()<=-320:
            car.spawn()
            print("spawned")


screen.exitonclick()