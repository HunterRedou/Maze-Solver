from cell import Cell
from TkinterClass import Window
import time
import random



class Maze():
    def __init__(self,
                 x1,
                 y1,
                 num_rows,
                 num_cols,
                 cell_size_x,
                 cell_size_y,
                 win = None,
                 seed = None):
        self.__x1 = x1
        self.__y1 = y1
        self.__num_rows = num_rows
        self.__num_cols = num_cols
        self.__cell_size_x = cell_size_x
        self.__cell_size_y = cell_size_y
        self.__win = win
        self.__cells = []
        self.__create_cells()
        self.__break_entrance_and_exit()
        if seed is not None:
            random.seed(seed)
        self.__break_walls_r(0,0)
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i,j)
        self.__reset_cells_visited()


    def __create_cells(self):
        for i in range(self.__num_cols):
            col_cells = []
            for j in range(self.__num_rows):
                col_cells.append(Cell(self.__win))
            self.__cells.append(col_cells)
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__draw_cell(i, j)

    def __draw_cell(self, i, j):
        if self.__win is None:
            return

        self.__i = (i * self.__cell_size_x) + self.__x1
        self.__j = (j * self.__cell_size_y) + self.__y1
        x2 = self.__i + self.__cell_size_x
        y2 = self.__j + self.__cell_size_y
        self.__cells[i][j].draw(self.__i,self.__j,x2,y2)
        self.__animate()

    def __animate(self):
        if self.__win is None:
            return

        self.__win.redraw()
        time.sleep(0.05)
    
    def __break_entrance_and_exit(self):
        self.__cells[0][0].has_top_wall = False
        self.__draw_cell(0, 0)
        self.__cells[self.__num_cols-1][self.__num_rows-1].has_bottom_wall = False
        self.__draw_cell(self.__num_cols-1, self.__num_rows-1)

    def __break_walls_r(self,i,j):
        self.__cells[i][j].visited = True
        while True:
            posi_direction = []

            if i > 0 and not self.__cells[i-1][j].visited:
                posi_direction.append((i-1,j))
            
            if i+1 < self.__num_cols and not self.__cells[i+1][j].visited:
                posi_direction.append((i+1,j))
            
            if j > 0 and not self.__cells[i][j-1].visited:
                posi_direction.append((i,j-1))
            
            if j+1 < self.__num_rows and not self.__cells[i][j+1].visited: 
                posi_direction.append((i,j+1))
            
            if len(posi_direction) == 0:
                self.__draw_cell(i,j)
                return

            ran_posi_dir = random.randrange(len(posi_direction))
            next_posi = posi_direction[ran_posi_dir]

            if next_posi[0] == i-1:
                self.__cells[i][j].has_left_wall = False
                self.__cells[i-1][j].has_right_wall = False
            if next_posi[0] == i+1:
                self.__cells[i][j].has_right_wall = False
                self.__cells[i+1][j].has_left_wall = False
            if next_posi[1] == j-1:
                self.__cells[i][j].has_top_wall = False
                self.__cells[i][j-1].has_bottom_wall = False
            if next_posi[1] == j+1:
                self.__cells[i][j].has_bottom_wall = False
                self.__cells[i][j+1].has_top_wall = False
            self.__break_walls_r(next_posi[0], next_posi[1])

    def __reset_cells_visited(self):
        for i in range(self.__num_cols):
            for j in range(self.__num_rows):
                self.__cells[i][j].visited = False

    def solve(self):
        return self._solve_r(0,0)
    
    def _solve_r(self, i = 0, j = 0):
        self.__animate()
        self.__cells[i][j].visited = True
        if i == self.__num_cols-1 and j == self.__num_rows-1:
            return True
        #right Wall

        if i < self.__num_cols - 1 and not self.__cells[i + 1][j].visited and not self.__cells[i][j].has_right_wall:
            self.__cells[i][j].draw_move(self.__cells[i+1][j])
            if self._solve_r(i+1,j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i+1][j], True)
            
        #left Wall

        if i > 0 and not self.__cells[i - 1][j].visited and not self.__cells[i][j].has_left_wall:
            self.__cells[i][j].draw_move(self.__cells[i-1][j])
            if self._solve_r(i-1,j):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i-1][j], True)

        #Bottom Wall
        if j < self.__num_rows - 1 and not self.__cells[i][j+1].visited and not self.__cells[i][j].has_bottom_wall:
            self.__cells[i][j].draw_move(self.__cells[i][j+1])
            if self._solve_r(i,j+1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j+1], True)
            
        #Top Wall

        if j > 0 and not self.__cells[i][j - 1].visited and not self.__cells[i][j].has_top_wall:
            self.__cells[i][j].draw_move(self.__cells[i][j-1])
            if self._solve_r(i,j-1):
                return True
            else:
                self.__cells[i][j].draw_move(self.__cells[i][j-1], True)
            
        return False
