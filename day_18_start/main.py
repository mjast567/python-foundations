import turtle as t
import Shapes
import random
tim = t.Turtle()
shape=Shapes.Shapes()
tim.shape("turtle")
tim_position_x=-50
tim.speed("fastest")
def change_color():
    R = random.random()
    B = random.random()
    G = random.random()
    random_color = (R, G, B)
    print(type(random_color))
    return random_color
amount_of_circles = 150
angle = 360/amount_of_circles
for _ in range(amount_of_circles):
    tim.circle(100)
    tim.color(change_color())
    tim.right(angle)




screen = t.Screen()
screen.exitonclick()
