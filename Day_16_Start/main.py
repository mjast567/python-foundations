import turtle
import prettytable
from prettytable import TableStyle

# timmy = turtle.Turtle()
# print(timmy)
# turtle.color("DarkOliveGreen")
# turtle.shape("turtle")
# turtle.turtlesize(5)
# turtle.forward(100)
# my_screen = turtle.Screen()
# print(my_screen.canvheight)
# print(my_screen.canvwidth)
# my_screen.exitonclick()
table = prettytable.PrettyTable()
table.add_column("Pokemon Name", ["Pikachu","Squirtle","Charmander"])
table.add_column("Type", ["Electric","Water","Fire"])
table.align = "l"
print(table)