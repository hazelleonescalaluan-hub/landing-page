from graphics import *

def draw_house(win):
    w1 = Point(300,500)
    w2 = Point(300,800)
    w3 = Point(600,800)
    w4 = Point(600,500)

    walls = Polygon(w1,w2,w3,w4)
    walls.setFill("burlywood")
    walls.setOutline("black")
    walls.draw(win)

    r1 = Point(270, 500)
    r2 = Point(450,300)
    r3 = Point(630, 500)
    roof = Polygon(r1,r2,r3)
    roof.setFill("firebrick")
    roof.setOutline("black")
    roof.draw(win)

    d1 = Point(420,650)
    d2 = Point(410,800)
    d3 = Point(470,800)
    d4 = Point(470,600)
    door = Polygon(d1,d2,d3,d4)
    door.setFill("saddlebrown")
    door.setOutline("black")
    door.draw(win)

    knob = Circle(Point(460,725), 5)
    knob.setFill("gold")
    knob.draw(win)

    win1 = Rectangle(Point(330,550), Point(390,610))
    win1.setFill("lightblue")
    win1.setOutline("black")
    win1.draw(win)

    win2 = Rectangle(Point(510,550), Point(570,610))
    win2.setFill("lightblue")
    win2.setOutline("black")
    win2.draw(win)

    for w in [win1, win2]:
        pass
    Line(Point(330, 580), Point(390, 580)).draw(win)
    Line(Point(540, 550), Point(540, 610)).draw(win)
    Line(Point(510, 580), Point(570, 580)).draw(win)

def main():
    win = GraphWin("My House", 1000, 1000)
    draw_house(win)
    win.getMouse()
    win.close()

main()