from .csp import ac3

def backtrack_search(csp):
    solutions = []
    recurse_backtrack(csp, {}, solutions)
    return solutions

def recurse_backtrack(csp, assignment, solutions):
    if is_complete(csp, assignment):
        solutions.append((dict(assignment)))
        return
    variable = (set(csp.variables) - set(assignment)).pop()
    for value in csp.domains[variable]:
        saved = {v: set(d) for v, d in csp.domains.items()}
        assignment[variable] = value
        csp.domains[variable] = {value}
        if ac3(csp):
            recurse_backtrack(csp, assignment, solutions)
        csp.domains = saved
        del assignment[variable]

def is_complete(csp, assignment):
    return set(csp.variables) == assignment.keys()