from turtle import Turtle
ALIGMENT = "center"
FONT = ("Courier", 24, "normal")
class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.color("white")
        self.penup()
        self.hideturtle()
        self.teleport(0,270)
        self.update_score()
    def update_score(self):
        self.write(f"Score = {self.score}", align = ALIGMENT, font = FONT)
    def refresh(self):
        self.clear()
        self.score += 1
        self.update_score()
    def game_over(self):
        self.color("red")
        self.goto(0,0)
        self.write("GAME OVER", align = ALIGMENT, font = FONT)