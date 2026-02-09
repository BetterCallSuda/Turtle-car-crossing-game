from turtle import Turtle

FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.level = 0
        self.hideturtle()
        self.update_scoreboard()

    def game_over(self):
        self.goto(0, 0)
        self.write("Game-Over", align="center", font=FONT)

    def update_scoreboard(self):
        self.clear()
        self.goto(-260, 250)
        self.level = self.level +1
        self.write(f"Level : {self.level}", align= "left", font=FONT)
