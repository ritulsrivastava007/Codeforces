#Accepted
t = int(input())
 
for _ in range(t):
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
 
    c = [(v + x - 1) // x for v in a]
    c.sort()
 
    ans = 0
 
    for i in range(n - 1):
        ans = max(ans, c[i] - (i + 1))
 
    print(ans)