import turtle as t
from turtle import Turtle, Screen
from snake import Snake
from snakefood import Snakefood
from scoreboard import Scoreboard
import random
# import colorgram
import time

# t.colormode(255)


my_beautiful = Turtle()
my_turtle = Turtle()
my_gobye = Turtle()

screen = Screen()

screen.setup(width=600, height=600)
screen.bgcolor('black')
screen.title("Snake Game")

screen.tracer(0)

snake = Snake()
snakefood = Snakefood() 
scoreboard = Scoreboard()

screen.listen()
screen.onkey(snake.snake_up, "Up")
screen.onkey(snake.snake_down,"Down")
screen.onkey(snake.snake_forward,'Right')
screen.onkey(snake.snake_backward,'Left')


starting_positions = [(0, 0), (-20, 0), (-40, 0)]

game_is_on = True

while game_is_on: 
    screen.update()
    time.sleep(0.1)

    snake.move()

    # let us detect the collision among the turtle and the food
    if snake.head.distance(snakefood) < 15:
        snakefood.refresh()
        snake.extend()
        scoreboard.increase_score()
        # print ("You have eaten a piece of Food!")
    if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
        # scoreboard.game_over()
        scoreboard.reset()
        snake.reset_snake()
        # game_is_on = False
    
    # detect collision with your own tail
    for segment in snake.segments:
        if segment == snake.head:
            pass
        elif snake.head.distance(segment) < 10:
            # game_is_on = False
            scoreboard.reset()
            snake.reset_snake()
            # scoreboard.game_over()

        # or we can use list slicing
        # for segment in snake.segments[1:]:
        #    if snake.head.distance(segment) < 10:
        #         game_is_on = False
        #         scoreboard.game_over()    

screen.exitonclick()        