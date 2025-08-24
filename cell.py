from TkinterClass import Line, Point


class Cell():
    def __init__(self, win = None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self.__x1 = -1
        self.__y1 = -1
        self.__x2 = -1
        self.__y2 = -1
        self.__win = win
        self.visited = False

    def draw(self, x1, y1, x2, y2):
        if self.__win is None:
            return

        self.__x1 = x1
        self.__y1 = y1
        self.__x2 = x2
        self.__y2 = y2
        if (self.has_left_wall == True):
            self.__win.draw_line(Line(Point(self.__x1, self.__y1),Point(self.__x1, self.__y2)), "black")
        else:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1),Point(self.__x1, self.__y2)),"white")

        if(self.has_right_wall == True):
            self.__win.draw_line(Line(Point(self.__x2, self.__y1),Point(self.__x2, self.__y2)),"black")
        else:
            self.__win.draw_line(Line(Point(self.__x2, self.__y1),Point(self.__x2, self.__y2)),"white")

        if (self.has_top_wall == True):
            self.__win.draw_line(Line(Point(self.__x1, self.__y1),Point(self.__x2, self.__y1)),"black")
        else:
            self.__win.draw_line(Line(Point(self.__x1, self.__y1),Point(self.__x2, self.__y1)),"white")

        if (self.has_bottom_wall == True):
            self.__win.draw_line(Line(Point(self.__x1, self.__y2),Point(self.__x2,self.__y2)),"black")
        else:
            self.__win.draw_line(Line(Point(self.__x1, self.__y2),Point(self.__x2, self.__y2)),"white")


    def get_center(self):
        center_x = (self.__x2 + self.__x1) // 2
        center_y = (self.__y2 + self.__y1) // 2
        return(center_x, center_y)

    def draw_move(self, to_cell, undo = False):
        start = self.get_center()
        end = to_cell.get_center()
        start_point = Point(start[0], start[1])
        end_point = Point(end[0], end[1])
        if undo == True:
            self.__win.draw_line(Line(start_point, end_point), "gray")
        else:
            self.__win.draw_line(Line(start_point, end_point), "red")



