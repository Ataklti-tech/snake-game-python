from turtle import Turtle
ALIGNMNET = "center"
FONT = ("sans-serif", 12, 'normal')

class Scoreboard(Turtle):
    """Class to create a score board for the game."""
    
    # 
    
    # with open("snakescoredata.txt", mode="w") as file:
    #     global mycontent
    #     mycontent = file.write(self.highscore)
    
    def __init__(self):
        super().__init__()
        self.score = 0
        # self.highscore = 0
        with open("snakescoredata.txt", mode="r") as data:
           self.highscore = int(data.read())
        # self.highscore = 0
        self.color("white")
        self.penup()
        self.goto(0, 270)
        self.hideturtle()
        self.update_scoreboard()
    
    
    def update_scoreboard(self):
        self.clear()
        self.write(f"Score: {self.score} HighScore: {self.highscore}", move=False, align = ALIGNMNET, font = FONT)
    
    
    def reset(self):
        if self.score > self.highscore:
            self.highscore = self.score
            with open("snakescoredata.txt", mode="w") as data:
                data.write(f"{self.highscore}")
        self.score = 0
        self.update_scoreboard()



    # def update_highscore_text(self):
    #     with open("snakescoredata.txt", mode="w") as file:
    #         file.write(self.highscore) 

    # def reading_highscore_file(self):
    #     with open("snakescoredata.txt") as scorefile:
    #        content = scorefile.read()
    #     return content
    
    # def game_over(self):
    #     self.goto(0,0)
    #     self.write("GAME OVER", move=False, align = ALIGNMNET, font = FONT)
    
    
    def increase_score(self):
        self.score += 1
        self.clear()    
        self.update_scoreboard()