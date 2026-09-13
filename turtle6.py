import turtle
screen =turtle.Screen()
tiny_turtle =turtle.Turtle
for i in range(3):
    for s in range(4):
        tiny_turtle.forward(50)
        tiny_turtle.right(90)
    tiny_turtle.penup()
    tiny_turtle.forward(60)
    tiny_turtle.pendown()
import turtle
screen =turtle.Screen()
tiny_turtle =turtle.Turtle()
for i in range(4):
    for j in range(4):
        tiny_turtle.forward(100)
        tiny_turtle.right(45)
import turtle
screen =turtle.Screen()
tiny_turtle =turtle.Turtle()
for i in range(12):
    tiny_turtle.right(30)
    for r in range(6):
        tiny_turtle.circle(50)
        tiny_turtle.right(60)


screen.mainloop()