from TkinterClass import Window, Point, Line
from cell import Cell

def main():

    win = Window(800,600)
    line_black = Line(Point(50,50), Point(400,50))
    win.draw_line(line_black, "black")
    cell = Cell(win)
    cell.draw(50,100,200,300)
    win.wait_for_close()

if __name__ == "__main__":
    main()
