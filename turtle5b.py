import turtle
screen =turtle.Screen()
tiny_turtle =turtle.Turtle()
print("Which shape would you like to draw?")
shape_choice =input("Square, Triangle, or Circle:").lower()
print("You want to draw a", shape_choice)
if shape_choice == "square":
    for _ in range(4):
       tiny_turtle.forward(100)
       tiny_turtle.right(90)
elif shape_choice == "triangle":
    for _ in range(3):
       tiny_turtle.forward(100)
       tiny_turtle.right(120)
elif shape_choice == "circle":
    tiny_turtle.circle(50)
else:
    print("Sorry, I don't know how to draw that shape")
        
screen.mainloop()