def is_v(e): return isinstance(e, str) and e.islower()
def is_c(e): return isinstance(e, (list, tuple))
def occ(v, e): return e == v or (is_c(e) and any(occ(v, a) for a in e[1:]))

def sub(s, e):
    if is_v(e): return s.get(e, e)
    return tuple([e[0]] + [sub(s, a) for a in e[1:]]) if is_c(e) else e

def unify(p1, p2):
    if not is_c(p1) or not is_c(p2):
        if p1 == p2: return {}
        if is_v(p1): return "FAIL" if occ(p1, p2) else {p1: p2}
        if is_v(p2): return "FAIL" if occ(p2, p1) else {p2: p1}
        return "FAIL"
    if p1[0] != p2[0] or len(p1) != len(p2): return "FAIL"
    
    subst = {}
    l1, l2 = list(p1), list(p2)
    for i in range(1, len(l1)):
        s = unify(l1[i], l2[i])
        if s == "FAIL": return "FAIL"
        if s:
            for j in range(i + 1, len(l1)):
                l1[j], l2[j] = sub(s, l1[j]), sub(s, l2[j])
            subst = {k: sub(s, v) for k, v in subst.items()} | s
    return subst


# --- Structural Inputs & Executions ---

# Case 1: Standard unification with a function nested argument
# Unifying: P(x, G(x)) and P(A, y)
in1_a = ('P', 'x', ('G', 'x'))
in1_b = ('P', 'A', 'y')
print(f"INPUT A:  {in1_a}")
print(f"INPUT B:  {in1_b}")
print(f"OUTPUT:   {unify(in1_a, in1_b)}\n")

# Case 2: Occurs check failure scenario
# Unifying: x and F(x)
in2_a = ('P', ('F', ('G', 'x')), 'B')
in2_b = ('P', ('F', ('G', 'A')), 'C')
print(f"INPUT A:  {in2_a}")
print(f"INPUT B:  {in2_b}")
print(f"OUTPUT:   {unify(in2_a, in2_b)}\n")

# Case 3: Structural Predicate Mismatch
# Unifying: P(A) and Q(A)
in3_a = ('P', 'A')
in3_b = ('Q', 'A')
print(f"INPUT A:  {in3_a}")
print(f"INPUT B:  {in3_b}")
print(f"OUTPUT:   {unify(in3_a, in3_b)}\n")

# Case 4: Multiple matching structural elements 
# Unifying: F(x, y) and F(A, B)
in4_a = ('F', 'x', 'x')
in4_b = ('F', ('G', 'y'), ('G', 'A'))
print(f"INPUT A:  {in4_a}")
print(f"INPUT B:  {in4_b}")
print(f"OUTPUT:   {unify(in4_a, in4_b)}")