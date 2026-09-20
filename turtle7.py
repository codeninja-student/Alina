import turtle
screen =turtle.Screen()
tiny_turtle =turtle.Turtle()
size =100

for i in range(4):
        tiny_turtle.forward(100)
        tiny_turtle.right(45)

radius = 10
for i in range(5):
    tiny_turtle.circle(radius)
    radius += 10
for y in range(3):
    for x in range(5):
        tiny_turtle.goto(x * 20, y * 20)
        tiny_turtle.dot()
    tiny_turtle.goto(0, y * 20)
for i in range(4):
    size + 20 * (i + 1)
    for r in range(4):
        tiny_turtle.forward(size)
        tiny_turtle.right(90)
    tiny_turtle.penup()
    tiny_turtle.forward(20)
    tiny_turtle.pendown()
screen.mainloop()