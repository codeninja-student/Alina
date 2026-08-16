import turtle
screen =turtle.Screen()
tiny_turtle =turtle.Turtle()
sides = 40
angle = 360 / sides
size =int(input("Enter the size of the shapes's side:"))
for _ in range(sides):
    tiny_turtle.forward(size)
    tiny_turtle.right(angle)


screen.mainloop()