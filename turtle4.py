import turtle
screen =turtle.Screen()
tiny_turtle =turtle.Turtle()
color =input("Enter the color for the Turtle:")
tiny_turtle.color(color)
distance =int(input("Enter how far to move:"))
tiny_turtle.forward(distance)

size =int(input("Enter the size of the shape:"))
for _ in range(4):
    tiny_turtle.forward(size)
    tiny_turtle.right(90)
size =int(input("Enter the size of the triangle's side:"))
for _ in range(3):
    tiny_turtle.forward(size)
    tiny_turtle.right(120)


screen.mainloop()