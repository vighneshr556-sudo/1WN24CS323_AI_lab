def cost(s):
    c=0
    for i in range(8):
        for j in range(i+1,8):
            if s[i]==s[j] or abs(s[i]-s[j])==abs(i-j):
                c+=1
    return c

s=list(map(int,input("Enter 8 queen row positions: ").split()))
t=10
iteration = 1

while t>0.01 and cost(s)>0:
    n=s[:]
    i=random.randint(0,7)
    n[i]=random.randint(0,7)
    d=cost(s)-cost(n)
    
    if d > 0:
        prob = 1.0
    else:
        prob = math.exp(d/t)
        
    print(f"Iteration {iteration:03d} | T: {t:.4f} | Conflicts: {cost(s)} | Prob: {prob:.4f}")
    
    if d>0 or random.random()<prob:
        s=n
        
    t*=0.5
    iteration += 1

print("\nFinal positions:",s)
print("Conflicts:",cost(s))
