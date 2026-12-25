from pysat.formula import Atom, And, Neg, CNF
from pysat.card import CardEnc, EncType
from pysat.solvers import Solver

def projective_plane(n):
    m = n * n + n + 1
    xs = [Atom(i + 1) for i in range(m * m)]

    conds = []

    # Yeah so CardEnc does some weird stuff that adds literals?
    # So we should probably do something that translates these (and auxiliary
    # literals)
    for i in range(0, m):
        lits = [j + 1 for j in range(m)]
        print(lits)
        conds.append(CardEnc.equals(lits=lits, bound=(n + 1)))

    result = And(xs[0], xs[0])
    result.clausify()

    print([c for c in result])

    cnf = CNF()
    cnf.extend([c for c in result])

    for cond in conds:
        print([c for c in cond])
        cnf.extend([c for c in cond])

    return cnf

cnf = projective_plane(1)

with Solver(bootstrap_with=cnf) as solver:
    if solver.solve():
        print(f"Sat with: {solver.get_model()}")
    else:
        print("Unsat")
