from collections import deque
class Literal:
    def __init__(self, predicate, args, negated=False):
        self.predicate = predicate
        self.args = tuple(args)
        self.negated = negated

    def __eq__(self, other):
        return (self.predicate == other.predicate and
                self.args == other.args and
                self.negated == other.negated)

    def __hash__(self):
        return hash((self.predicate, self.args, self.negated))

    def __repr__(self):
        prefix = "~" if self.negated else ""
        return f"{prefix}{self.predicate}({', '.join(self.args)})"
def is_variable(term):
    return isinstance(term, str) and term.islower()

def occur_check(var, x, subst):
    if var == x:
        return True
    elif is_variable(x) and x in subst:
        return occur_check(var, subst[x], subst)
    return False

def unify_var(var, x, subst):
    if var in subst:
        return unify(subst[var], x, subst)
    elif x in subst:
        return unify(var, subst[x], subst)
    elif occur_check(var, x, subst):
        return None
    else:
        new_subst = subst.copy()
        new_subst[var] = x
        return new_subst

def unify(x, y, subst=None):
    if subst is None:
        subst = {}
    if x == y:
        return subst
    elif is_variable(x):
        return unify_var(x, y, subst)
    elif is_variable(y):
        return unify_var(y, x, subst)
    elif isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        if not x:
            return subst
        head_subst = unify(x[0], y[0], subst)
        if head_subst is None:
            return None
        return unify(x[1:], y[1:], head_subst)
    else:
        return None

def apply_substitution(clause, subst):
    new_literals = set()
    for lit in clause:
        new_args = []
        for arg in lit.args:
            while arg in subst:
                arg = subst[arg]
            new_args.append(arg)
        new_literals.add(Literal(lit.predicate, new_args, lit.negated))
    return frozenset(new_literals)
def resolve(ci, cj):
    resolvents = []
    for li in ci:
        for lj in cj:
            if li.predicate == lj.predicate and li.negated != lj.negated:
                subst = unify(li.args, lj.args, {})
                if subst is not None:
                    remaining = (set(ci) - {li}) | (set(cj) - {lj})
                    resolvent = apply_substitution(remaining, subst)
                    resolvents.append((resolvent, subst))
    return resolvents
def fol_resolution_prove(kb_clauses, original_query_str, negated_query):
    parent_map = {c: None for c in kb_clauses}
    parent_map[negated_query] = None

    sos_queue = deque([negated_query])
    all_clauses = list(kb_clauses) + [negated_query]

    print("--- Knowledge Base & Negated Query ---")
    for idx, c in enumerate(all_clauses, 1):
        tag = " [Negated Query]" if c == negated_query else ""
        print(f"C{idx}: {set(c)}{tag}")

    print("\n--- Resolving (Goal-Directed) ---")
    step = 1

    while sos_queue:
        current_clause = sos_queue.popleft()

        for other_clause in list(all_clauses):
            if current_clause == other_clause:
                continue

            for resolvent, subst in resolve(current_clause, other_clause):
                print(f"Step {step}: Resolve {set(current_clause)}  AND  {set(other_clause)}")
                if subst:
                    print(f"        Unification : {subst}")
                print(f"        Resolvent   : {set(resolvent) if resolvent else '{} (EMPTY CLAUSE - CONTRADICTION!)'}\n")
                step += 1

                if len(resolvent) == 0:
                    parent_map[resolvent] = (current_clause, other_clause, subst)
                    print("==========================================")
                    print("CONTRADICTION REACHED ({})!")
                    print(f"Therefore, '{original_query_str}' is PROVED VALID.")
                    print("==========================================")
                    return True

                if resolvent not in parent_map:
                    parent_map[resolvent] = (current_clause, other_clause, subst)
                    all_clauses.append(resolvent)
                    sos_queue.append(resolvent)

    print("No contradiction found. Query cannot be proved.")
    return False
if __name__ == "__main__":
    KB = [
        frozenset([Literal("food", ["x"], True), Literal("likes", ["John", "x"], False)]),
        frozenset([Literal("food", ["Apple"], False)]),
        frozenset([Literal("food", ["Vegetables"], False)]),
        frozenset([Literal("eats", ["y", "z"], True), Literal("killed", ["y"], False), Literal("food", ["z"], False)]),
        frozenset([Literal("eats", ["Anil", "Peanuts"], False)]),
        frozenset([Literal("alive", ["Anil"], False)]),
        frozenset([Literal("eats", ["Anil", "w"], True), Literal("eats", ["Harry", "w"], False)]),
        frozenset([Literal("killed", ["g"], False), Literal("alive", ["g"], False)]),
        frozenset([Literal("alive", ["k"], True), Literal("killed", ["k"], True)]),
    ]

    negated_query = frozenset([Literal("likes", ["John", "Peanuts"], True)])
    fol_resolution_prove(KB, "likes(John, Peanuts)", negated_query)