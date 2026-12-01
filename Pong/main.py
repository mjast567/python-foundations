from ball import Ball
from turtle import Screen
from paddle import Paddle
import time

from scoreboard import Scoreboard

screen = Screen()
screen.addshape("seba_final.gif")
r_paddle = Paddle(350)
l_paddle = Paddle(-350)
ball = Ball()
scoreboard = Scoreboard()
screen.setup(width=800, height=600)
screen.bgcolor("black")
screen.title("Pong Game")
screen.tracer(0)

game_is_on = True
screen.listen()
screen.onkey(l_paddle.up, "w")
screen.onkey(l_paddle.down, "s")
screen.onkey(r_paddle.up, "Up")
screen.onkey(r_paddle.down, "Down")
ball.shape("seba_final.gif")
while game_is_on:
    time.sleep(ball.move_speed)
    screen.update()
    ball.move()
    if ball.ycor() >= 290 or ball.ycor() <= -280:
        ball.bounce_y()
    if ball.distance(r_paddle) < 50 and ball.xcor() >= 330 or ball.distance(l_paddle) < 50 and ball.xcor() <= -330:
        ball.bounce_x()
    if ball.xcor() > 390:
        ball.reset()
        scoreboard.l_point()
        time.sleep(1)
    elif ball.xcor() < -390:
        ball.reset()
        scoreboard.r_point()
        time.sleep(1)


screen.exitonclick()