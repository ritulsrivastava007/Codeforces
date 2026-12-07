#Accepted

t = int(input())
 
for _ in range(t):
    x = int(input())
    ans = x
 
    for c in range(x + 1):
        lo, hi = 1, x
 
        while lo < hi:
            a = (lo + hi) // 2
            k = min(a, c + 1)
 
            damage = k * (2 * (c + 1) - k + 1) // 2
            damage += max(0, a - (c + 1))
 
            if damage >= x:
                hi = a
            else:
                lo = a + 1
 
        ans = min(ans, c + lo)
 
    print(ans)
    