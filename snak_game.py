
import turtle
import random
import time

score = 0
high_score = 0
segments = []

# Game window
screen = turtle.Screen()
screen.title("Snake Game")
screen.bgcolor("black")
screen.setup(width=600, height=600)
screen.tracer(0)

# Snake head
head = turtle.Turtle()
head.shape("square")
head.color("lime")
head.penup()
head.goto(0, 0)
head.direction = "stop"

# Food
food = turtle.Turtle()
food.shape("circle")
food.color("red")
food.penup()
food.goto(0, 100)

# Score
pen = turtle.Turtle()
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write("Score: 0 | High Score: 0",
          align="center",
          font=("Arial", 18, "normal"))


# Movement functions
def go_up():
    if head.direction != "down":
        head.direction = "up"


def go_down():
    if head.direction != "up":
        head.direction = "down"


def go_left():
    if head.direction != "right":
        head.direction = "left"


def go_right():
    if head.direction != "left":
        head.direction = "right"


def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)

    elif head.direction == "down":
        head.sety(head.ycor() - 20)

    elif head.direction == "left":
        head.setx(head.xcor() - 20)

    elif head.direction == "right":
        head.setx(head.xcor() + 20)


def update_score():
    pen.clear()
    pen.write(
        f"Score: {score} | High Score: {high_score}",
        align="center",
        font=("Arial", 18, "normal")
    )


def reset_game():
    global score

    head.goto(0, 0)
    head.direction = "stop"

    for segment in segments:
        segment.hideturtle()

    segments.clear()
    score = 0
    update_score()


# Keyboard controls
screen.listen()
screen.onkeypress(go_up, "Up")
screen.onkeypress(go_down, "Down")
screen.onkeypress(go_left, "Left")
screen.onkeypress(go_right, "Right")


# Main game loop
while True:

    screen.update()

    # Check wall collision
    if (head.xcor() > 280 or
        head.xcor() < -280 or
        head.ycor() > 240 or
        head.ycor() < -280):

        reset_game()

    # Check food collision
    if head.distance(food) < 20:

        x = random.randrange(-260, 280, 20)
        y = random.randrange(-260, 240, 20)
        food.goto(x, y)

        # Add snake body
        new_segment = turtle.Turtle()
        new_segment.shape("square")
        new_segment.color("green")
        new_segment.penup()

        segments.append(new_segment)

        # Increase score
        score += 10

        if score > high_score:
            high_score = score

        update_score()

    # Move body
    for index in range(len(segments) - 1, 0, -1):

        x = segments[index - 1].xcor()
        y = segments[index - 1].ycor()

        segments[index].goto(x, y)

    if len(segments) > 0:
        segments[0].goto(head.xcor(), head.ycor())

    move()

    # Check body collision
    for segment in segments:
        if head.distance(segment) < 15:
            reset_game
            break

    time.sleep(0.12)