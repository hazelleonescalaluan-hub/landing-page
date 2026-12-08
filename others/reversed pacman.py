from graphics import *
import math

win = GraphWin("Reversed Pacman - Polar Coordinates", 500, 500)
win.setBackground("black")

cx = 250   # center x
cy = 250   # center y
r = 100    # radius

points = []

# Pacman facing LEFT: the mouth is at 180 degrees.
# The mouth opens from 140 to 220 degrees,
# so the body goes from 220 up to 500 (500 is the same as 140).
for angle in range(220, 501):

    theta = math.radians(angle)

    x = cx + r * math.cos(theta)
    y = cy + r * math.sin(theta)

    points.append(Point(x, y))

# add the center point to close the mouth
points.append(Point(cx, cy))

# connect the first point to the center too
points.append(points[0])

# Connect consecutive points
for i in range(len(points) - 1):
    line = Line(points[i], points[i + 1])
    line.setFill("yellow")
    line.setWidth(3)
    line.draw(win)

# eye (also found with polar coordinates)
eye_theta = math.radians(295)
eye_x = cx + 50 * math.cos(eye_theta)
eye_y = cy + 50 * math.sin(eye_theta)

eye = Circle(Point(eye_x, eye_y), 7)
eye.setFill("white")
eye.draw(win)

win.getMouse()
win.close()