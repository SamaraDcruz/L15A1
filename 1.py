import turtle
turtle.Screen().bgcolor("pink")
turtle.Screen().setup(500,400)
polygon = turtle.Turtle()

num_sides = 6 #variable
side_length = 90
angle = 360.0 / num_sides
#iterate loop for total number of sides
for i in range(num_sides):
    polygon.forward(side_length)
    polygon.right(angle)

turtle.done()