# import turtle
# import random

# # Setup the canvas
# screen = turtle.Screen()
# screen.bgcolor("black")
# t = turtle.Turtle()
# t.speed(0)
# t.width(2)

# # Set "infectious" colors
# colors = ["#39FF14", "#1B4D3E", "#7FFF00", "#00FF7F"]

# def draw_virus_structure():
#     for i in range(180):
#         # Pick a random toxic green color
#         t.pencolor(random.choice(colors))
        
#         # Move forward and create the "spikes"
#         t.forward(i * 2)
#         t.left(145) # The angle creates the complex overlap
        
#         # Add small nodes at the ends of spikes
#         if i % 10 == 0:
#             t.circle(3)

#     t.hideturtle()

# # Execute the drawing
# draw_virus_structure()

# # Keep the window open
# turtle.done()


import turtle

a = 0 
b = 0
turtle.bgcolor("black")
turtle.speed(0)
turtle.pencolor("green")    
turtle.penup()
turtle.goto(0, 200)
turtle.pendown()

while True:
    turtle.forward(a)
    turtle.right(b)
    a += 3
    b += 1
    if b == 200:
        break

turtle.exitonclick()