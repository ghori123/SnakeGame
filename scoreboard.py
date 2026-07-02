from turtle import Turtle
ALIGNMENT = "center"
FONT = ("Arial", 22, "normal")

class scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.score = 0
        with open("data.txt") as data:
            self.high_scrore = int(data.read())
        self.color("white")
        self.penup()
        self.goto(0,270)
        self.hideturtle()
        self.update_scoreboard()

    def update_scoreboard(self):
        self.clear()
        self.write(f"score: {self.score} high score: {self.high_scrore}", align=ALIGNMENT, font=FONT)

    def reset(self):
        if self.score > self.high_scrore:
            self.high_scrore = self.score
            with open("data.txt", "w") as data:
                data.write(f"{self.high_scrore}")
        self.score= 0
        self.update_scoreboard()

    def increase_score(self):
        self.score +=1
        self.update_scoreboard()
        