from graphics import *




def draw_house(win):

    w = win.getWidth()
    h = win.getHeight()
    
    r = Rectangle(Point(200, 500), Point(400, 650))
    r.setFill(color_rgb(255, 253, 208))
    r.setOutline(color_rgb(0, 0, 0))
    r.draw(win)

    rect = Rectangle(Point(250, 600), Point(350, 550))
    rect.setFill(color_rgb(0, 0, 0))
    rect.draw(win)

    poly = Polygon(Point(300, 400), Point(150, 500), Point(450, 500))
    poly.setFill(color_rgb(150, 70, 42))
    poly.setOutline(color_rgb(0, 0, 0))
    poly.draw(win)

def draw_mountain(win):
    
    
    padding = 10

    m1 = Polygon(Point(0, 250), Point(256, 0), Point(512-padding, 250))
    m1.setFill(color_rgb(34, 139, 34))
    m1.setOutline(color_rgb(0, 0, 0))
    m1.draw(win)

    m2 = Polygon(Point(512+padding, 250), Point(768, 0), Point(1024, 250))
    m2.setFill(color_rgb(34, 139, 34))
    m2.setOutline(color_rgb(0, 0, 0))
    m2.draw(win)

def draw_highway(win):
    h = win.getHeight()
    padding = 10


    l1 = Line(
        Point(500 - padding, h),
        Point(500, 250)
    )
    l1.setOutline(color_rgb(0, 0, 0))
    l1.draw(win)


    l2 = Line(
        Point(600 + padding, h),
        Point(524, 250)
    )
    l2.setOutline(color_rgb(0, 0, 0))
    l2.draw(win)


def main():
    win = GraphWin("House", 1024, 720)

    w = win.getWidth()
    h = win.getHeight()

    padding = 20


    draw_house(win)
    draw_mountain(win)
    draw_highway(win)

    win.getMouse()
    win.close()

main()