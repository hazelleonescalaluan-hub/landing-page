from graphics import *
import math

win = GraphWin("PACMAN", 400, 400)

cx, cy, r = 200, 200, 100


points = [Point(cx, cy)]
for deg in range (45, 316):
    a = math.radians(deg)
    x = cx + r * math.cos(a)
    y = cy - r * math.sin(a)
    points.append(Point(x, y))

body = Polygon(points)
body.setFill("yellow")
body.setOutline("black")
body.draw(win)

win.getMouse()
win.close()