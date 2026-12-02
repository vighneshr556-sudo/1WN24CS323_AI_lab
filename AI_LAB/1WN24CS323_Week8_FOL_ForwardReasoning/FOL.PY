import itertools

counter = itertools.count(1)


def is_var(x):
    return isinstance(x, str) and x.startswith("?")


def subst(theta, fact):
    return tuple(theta.get(arg, arg) for arg in fact)


def unify(x, y, theta=None):
    theta = {} if theta is None else theta.copy()
    if len(x) != len(y) or x[0] != y[0]:
        return None
    for a, b in zip(x[1:], y[1:]):
        a, b = theta.get(a, a), theta.get(b, b)
        if a == b:
            continue
        elif is_var(a):
            theta[a] = b
        elif is_var(b):
            theta[b] = a
        else:
            return None
    return theta


def standardize(rule):
    premises, conclusion = rule
    n = next(counter)
    rename = lambda f: tuple(f"{a}_{n}" if is_var(a) else a for a in f)
    return [rename(p) for p in premises], rename(conclusion)


def match_all(premises, kb, theta={}):
    if not premises:
        return [theta]
    results = []
    for fact in kb:
        new_theta = unify(subst(theta, premises[0]), fact, theta)
        if new_theta is not None:
            results.extend(match_all(premises[1:], kb, new_theta))
    return results


def fol_fc_ask(kb, rules, alpha):
    kb = list(kb)
    for fact in kb:
        if (phi := unify(fact, alpha)) is not None:
            return phi

    while True:
        new = []
        for rule in rules:
            premises, q = standardize(rule)
            for theta in match_all(premises, kb):
                q_prime = subst(theta, q)
                if not any(unify(q_prime, s) is not None for s in kb + new):
                    new.append(q_prime)
                    if (phi := unify(q_prime, alpha)) is not None:
                        return phi
        if not new:
            return False
        kb.extend(new)


kb = [
    ("Parent", "Arthur", "Bob"),
    ("Parent", "Bob", "David"),
    ("Parent", "David", "Charlie"),
    ("Male", "Arthur"),
    ("Male", "Bob"),
    ("Male", "David"),
    ("Male", "Charlie")
]

rules = [
    ([("Parent", "?x", "?y"), ("Male", "?x")], ("Father", "?x", "?y")),
    ([("Father", "?x", "?y"), ("Parent", "?y", "?z")], ("Grandfather", "?x", "?z")),
    ([("Grandfather", "?x", "?y"), ("Parent", "?y", "?z")], ("GreatGrandfather", "?x", "?z"))
]

queries = [
    ("Father", "Arthur", "Bob"),
    ("Father", "Bob", "?who"),
    ("Grandfather", "Arthur", "David"),
    ("Grandfather", "?who", "Charlie"),
    ("GreatGrandfather", "Arthur", "?who")]