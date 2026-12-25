from .csp import CSP, ac3, build_csp
from .backtracking import backtrack_search
from random import choice

class Solver:
    def __init__(self, board, state):
        self.board = board
        self.state = state
        self.csp = CSP(*build_csp(board, state))

    def solve(self):
        self.state.visible_cells = self.board.result(self.state.visible_cells, choice(self.board.actions(self.state.visible_cells)))
        while not self.board.is_terminal(self.state.visible_cells):
            self.csp = CSP(*build_csp(self.board, self.state))
            ac3(self.csp)
            safe = [v for v, d in self.csp.domains.items() if d == {0}]

            if not safe:
                solutions = backtrack_search(self.csp)
                safe = [v for v in self.csp.variables
                        if all(s[v] == 0 for s in solutions)]

            if not safe:
                safe = [choice(self.board.actions(self.state.visible_cells))]

            for tile in safe:
                self.state.visible_cells = self.board.result(self.state.visible_cells, tile)
        return self.board.utility(self.state.visible_cells)