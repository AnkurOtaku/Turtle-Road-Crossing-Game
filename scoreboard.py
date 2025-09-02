from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    level = 1

    def __init__(self):
        super().__init__()
        self.penup()
        self.hideturtle()
        self.goto(-240,260)
        self.write(f'Level : {self.level}', False, 'center', ('Arial', 20, 'normal'))

    def update(self):
        self.clear()
        self.level += 1
        self.write(f'Level : {self.level}', False, 'center', ('Arial', 20, 'normal'))

    def game_over(self):
        # self.clear()
        # self.write(f'Level : {self.level}', False, 'center', ('Arial', 20, 'normal'))
        self.home()
        self.write(f'GAME OVER', False, 'center', ('Arial', 20, 'normal'))