from random import sample

class State:
    MINE = 9
    def __init__(self, col, row):
        self.row = row
        self.col = col
        self.visible_cells = [[0 for c in range(col)] for r in range(row)]
    

