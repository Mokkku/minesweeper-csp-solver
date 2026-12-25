from board.board import Board
from board.state import State
from solvers.csp import CSP, build_csp, ac3
from solvers.backtracking import backtrack_search
from solvers.solver import Solver

def main():
    wins = 0
    attempts = 1
    for _ in range(attempts):
        board = Board(30, 16, 99)
        state = State(30, 16)

        solver = Solver(board, state)
        wins += solver.solve()

    print(wins)

    for row in state.visible_cells:
        print(*row)
    print("")
    for row in board.grid:
        print(*row)

if __name__ == "__main__":
    main()