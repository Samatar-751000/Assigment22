import turtle
turtle.bgcolor("black")
pen = turtle.Turtle()
pen.speed(0)
pen.color("sienna")
pen.left(90)
def branch(size):
    pen.width(size / 10)
    pen.forward(size)
    if size < 10:
        pen.dot(8, "lime")
    else:
        pen.left(25)
        branch(size * 0.75)
        pen.right(50)
        branch(size * 0.75)
        pen.left(25)
    pen.backward(size)
branch(100)
turtle.done()