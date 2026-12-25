from random import sample
from collections import deque

class Board:
    MINE = 9
    def __init__(self, col, row, mines):
        self.col = col
        self.row = row
        self.mines = mines
        self.mine_position = []
        self.grid = None

    def neighbours(self, r, c):
        for nr in range(max(r - 1, 0), min(r + 2, self.row)):
            for nc in range(max(c - 1, 0), min(c + 2, self.col)):
                if (nr, nc) != (r, c):
                    yield nr, nc

    def make_board(self, safe):
        cells = [(r, c) for r in range(self.row) for c in range(self.col) if (r, c) != safe]
        mines = sample(cells, self.mines)

        grid = [[0] * self.col for _ in range(self.row)]
        for r, c in mines:
            grid[r][c] = Board.MINE
        for r, c in mines:
            for nr, nc in self.neighbours(r, c):
                if grid[nr][nc] != Board.MINE:
                    grid[nr][nc] += 1
        return grid

    def actions(self, state):
        actions = []
        for r in range(len(state)):
            for c in range(len(state[r])):
                if state[r][c] == 0:
                    actions.append((r, c))
        return actions

    def result(self, state, action):
        if self.grid is None:
            self.grid = self.make_board(action)
        new_state  = [row[:] for row in state]
        new_state[action[0]][action[1]] = 1
        self.flood_fill(new_state, action)
        return new_state

    def flood_fill(self, state, seed_point):
        queue = deque()
        queue.append(seed_point)

        while queue:
            r, c = queue.popleft()
            if self.grid[r][c] != 0:
                continue
            for nr, nc in self.neighbours(r, c):
                if state[nr][nc] == 0:
                    queue.append((nr, nc))
                    state[nr][nc] = 1

    def is_terminal(self, state):
        opened = 0
        for r in range(len(state)):
            for c in range(len(state[r])):
                if state[r][c] == 1:
                    if self.grid[r][c] == Board.MINE:
                        return True
                    opened += 1
        return opened == self.row * self.col - self.mines

    def utility(self, state):
        if self.is_terminal(state):
            opened = 0
            for r in range(len(state)):
                for c in range(len(state[r])):
                    if state[r][c] == 1:
                        if self.grid[r][c] == Board.MINE:
                            return True
                        opened += 1
            return opened == self.row * self.col - self.mines
        return False

                                        
                    