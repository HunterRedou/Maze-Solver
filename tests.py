import unittest
from Maze import Maze

class Tests(unittest.TestCase):
    def test_maze_create_cells(self):
        num_cols = 12
        num_rows = 10
        m1 = Maze(0,0,num_rows,num_cols,10,10)
        
        self.assertEqual(len(m1._Maze__cells), num_cols)

        self.assertEqual(len(m1._Maze__cells[0]), num_rows)


    def test_maze_large_cells(self):
        num_cols = 100
        num_rows = 100
        m2 = Maze(50,50,num_rows,num_cols,10,10)

        self.assertEqual(len(m2._Maze__cells),num_cols)

        self.assertEqual(len(m2._Maze__cells), num_rows)

    def test_maze_zero_cells(self):
        num_cols = 0
        num_rows = 0
        m3 = Maze(0,0,num_rows,num_cols,10,10)

        self.assertEqual(len(m3._Maze__cells), num_cols)

        self.assertEqual(len(m3._Maze__cells), num_rows)

    def test_maze_extrance_exit(self):
        num_cols = 3
        num_rows = 3
        m4 = Maze(0,0,num_rows,num_cols,10,10)
        m4._Maze__break_entrance_and_exit()
        assert not m4._Maze__cells[0][0].has_top_wall
        assert not m4._Maze__cells[m4._Maze__num_cols-1][m4._Maze__num_rows-1].has_bottom_wall


if __name__ == "__main__":
    unittest.main()
