from random import choice
from solvers.csp import CSP, build_csp, ac3
from solvers.backtracking import backtrack_search

def get_marks(board, state):
    hidden = [(r, c) for r in range(board.row) for c in range(board.col)
              if state.visible_cells[r][c] != 1]
    if len(hidden) == board.row * board.col:          # first move
        return {(board.row // 2, board.col // 2): "yellow"}

    csp = CSP(*build_csp(board, state))
    ac3(csp)
    safe = [v for v, d in csp.domains.items() if d == {0}]
    mines = [v for v, d in csp.domains.items() if d == {1}]
    solutions = []

    if not safe:
        solutions = backtrack_search(csp)
        safe = [v for v in csp.variables if all(s[v] == 0 for s in solutions)]
        mines = [v for v in csp.variables if all(s[v] == 1 for s in solutions)]

    marks = {tile: "red" for tile in mines}
    for tile in safe:
        marks[tile] = "green"

    if not safe:                                      # have to guess
        options = [t for t in hidden if t not in mines]
        frontier = [t for t in options if t in csp.variables]
        if frontier:
            guess = min(frontier, key=lambda t: sum(s[t] for s in solutions))
        else:
            guess = choice(options)
        marks[guess] = "yellow"

    return marks