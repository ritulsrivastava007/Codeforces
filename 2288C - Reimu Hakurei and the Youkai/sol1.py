#wrong answer on test1
def solve():
    n, x = map(int, input().split())
    a = list(map(int, input().split()))
 
    a = [(v + x - 1) // x for v in a]
    a.sort()
 
    ans = 0
    current = 0
 
    for i in range(n - 1):
        if a[i] > current:
            ans += 1
            current += 1
 
    print(ans)
 
 
t = int(input())
 
for _ in range(t):
    solve()
    
