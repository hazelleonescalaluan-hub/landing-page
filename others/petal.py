from graphics import *
import math

win = GraphWin("Flower Petal - Polar Coordinates", 500, 500)
win.setBackground("white")

cx = 250        # center x
cy = 250        # center y
size = 180      # how long each petal is
petals = 5      # number of petals

points = []

for angle in range(0, 361):

    theta = math.radians(angle)

    # polar equation of a flower (rose curve)
    r = size * math.cos(petals * theta)

    x = cx + r * math.cos(theta)
    y = cy + r * math.sin(theta)

    points.append(Point(x, y))

# Connect consecutive points
for i in range(len(points) - 1):
    line = Line(points[i], points[i + 1])
    line.setFill("deeppink")
    line.setWidth(2)
    line.draw(win)

# center of the flower
center = Circle(Point(cx, cy), 15)
center.setFill("yellow")
center.draw(win)

win.getMouse()
win.close()