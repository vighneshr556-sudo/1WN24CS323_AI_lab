from itertools import product

def imp(a,b):
    return not a or b

for p,q,r in product([True,False],repeat=3):
    kb=imp(q,p) and imp(p,not q) and (q or r)
    print(p,q,r,kb)

print("KB entails R:", all(not (imp(q,p) and imp(p,not q) and (q or r)) or r for p,q,r in product([True,False],repeat=3)))
print("KB entails R->P:", all(not (imp(q,p) and imp(p,not q) and (q or r)) or imp(r,p) for p,q,r in product([True,False],repeat=3)))
print("KB entails Q->R:", all(not (imp(q,p) and imp(p,not q) and (q or r)) or imp(q,r) for p,q,r in product([True,False],repeat=3)))

