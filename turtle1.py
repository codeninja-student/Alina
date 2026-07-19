import turtle
screen = turtle.Screen()
tiny_turtle = turtle.Turtle()
tiny_turtle.shape("turtle")
tiny_turtle.color("skyblue2")
tiny_turtle.forward(100)
tiny_turtle.right(90)
tiny_turtle.pensize(1)
tiny_turtle.color("skyblue4")
tiny_turtle.forward(100)
tiny_turtle.right(90)
tiny_turtle.pensize(10)
tiny_turtle.forward(100) 
tiny_turtle.right(90)
tiny_turtle.color("blue")
tiny_turtle.forward(100) 
tiny_turtle.right(90)   
tiny_turtle.forward(100)

size = 1
for i in range(480):
    tiny_turtle.pensize(size)
    tiny_turtle.forward(100)
    tiny_turtle.right(90)
    size = size + 2

screen.mainloop()