from graphics import *
import math

win = GraphWin("Star - Polar Coordinates", 500, 500)
win.setBackground("black")

cx = 250        # center x
cy = 250        # center y
outer = 180     # radius of the star tips
inner = 70      # radius of the dents between the tips

points = []

# 5 tips + 5 dents = 10 corners, so we turn 36 degrees each time.
# range(11) makes the 11th point go back to the start.
for i in range(11):

    # start at -90 degrees so one tip points up
    angle = -90 + i * 36
    theta = math.radians(angle)

    # even corners are tips, odd corners are dents
    if i % 2 == 0:
        r = outer
    else:
        r = inner

    x = cx + r * math.cos(theta)
    y = cy + r * math.sin(theta)

    points.append(Point(x, y))

# Connect consecutive points
for i in range(len(points) - 1):
    line = Line(points[i], points[i + 1])
    line.setFill("yellow")
    line.setWidth(3)
    line.draw(win)

win.getMouse()
win.close()