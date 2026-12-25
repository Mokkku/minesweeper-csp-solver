from collections import deque

def build_csp(board, state):
    state = state.visible_cells
    variables = set()
    domains = {0, 1}
    constraints = {}

    # variables
    opened_tiles = []
    for r in range(len(state)):
        for c in range(len(state[r])):
            if state[r][c] == 1:
                opened_tiles.append((r,c)) 
    for tile in opened_tiles:
        # variables and constraints
        adj_hidden_tiles = []
        for nr, nc in board.neighbours(tile[0], tile[1]):
            if state[nr][nc] == 1:
                continue
            if (nr, nc) not in variables:
                variables.add((nr, nc))
            adj_hidden_tiles.append((nr, nc))
        if adj_hidden_tiles:
            constraints[tile] = (adj_hidden_tiles, board.grid[tile[0]][tile[1]])
    
    # domains
    domains = {v: {0, 1} for v in variables}

    return variables, domains, constraints

def ac3(csp):    
    agenda = deque()

    for constraint in csp.constraints:
        for tile in csp.constraints[constraint][0]:
            agenda.append((tile, csp.constraints[constraint]))

    while agenda:
        xi, xj = agenda.popleft()
        if revise(csp, xi, xj):
            if len(csp.domains[xi]) == 0: return False
            for constraint in csp.constraints:
                tiles = csp.constraints[constraint][0]
                if xi in tiles:
                    for tile in tiles:
                        if tile != xi:
                            agenda.append((tile, csp.constraints[constraint]))
    return True

def revise(csp, xi, xj):
    revised = False
    for x in list(csp.domains[xi]):
        target = xj[1] - x
        min_sum = 0
        max_sum = 0
        for variable in xj[0]:
            if variable == xi:
                continue
            min_sum += min(csp.domains[variable])
            max_sum += max(csp.domains[variable])
        if target < min_sum or target > max_sum:
            csp.domains[xi].discard(x)
            revised = True
    return revised
            



class CSP:
    def __init__(self, variables, domains, constraints):
        self.variables = variables
        self.domains = domains
        self.constraints = constraints

    def __str__(self):
        return f"Variables: {self.variables}\nDomain: {self.domains}\nConstraints: {self.constraints}" 

    