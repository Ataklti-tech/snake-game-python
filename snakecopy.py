import turtle

# Create the snake head
snake_head = turtle.Turtle()
snake_head.shape("square")
snake_head.color("green")
snake_head.penup()
snake_head.speed(0)  # Set the drawing speed to the maximum

# Initial direction
direction = "right"

# Functions to change direction
def go_left():
    global direction
    if direction != "right":
        direction = "left"

def go_right():
    global direction
    if direction != "left":
        direction = "right"

# Keyboard bindings
turtle.listen()
turtle.onkeypress(go_left, "Left")
turtle.onkeypress(go_right, "Right")
turtle.listen()
# Main game loop
while True:
    if direction == "right":
        snake_head.setx(snake_head.xcor() + 20)
    elif direction == "left":
        snake_head.setx(snake_head.xcor() - 20)

    # Add more conditions for up and down if needed

    # You can also add collision detection logic here

    # Delay the game to control the speed of the snake
    turtle.delay(100)  # 100 milliseconds

# Uncomment the following line to run the Turtle main loop
# turtle.mainloop()
