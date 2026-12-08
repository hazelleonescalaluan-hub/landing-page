from graphics import *

def lines(win,p1,p2,p3,p4,p5):
    line1 = Line(p1,p2)
    line2 = Line(p2,p3)
    line3 = Line(p3,p4)
    line4 = Line(p4,p5)
    line5 = Line(p5,p1)

    line1.draw(win)
    line2.draw(win)
    line3.draw(win)
    line4.draw(win)
    line5.draw(win)

def filled_shape(win, p1,p2,p3,p4,p5):
    poly = Polygon(p1,p2,p3,p4,p5)
    poly.setFill("skyblue")
    poly.setOutline("black")
    poly.draw(win)



def main():
    win = GraphWin("Line Example", 1000, 1000)

    p1 = Point(100,200)
    p2 = Point(600,200)
    p3 = Point(500,800)
    p4 = Point(800,500)
    p5 = Point(200,600)

    filled_shape(win, p1,p2,p3,p4,p5)
    lines(win,p1,p2,p3,p4,p5)

    win.getMouse()
    win.close()

main()
filled_shape()
lines()