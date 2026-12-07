#Accepted

t = int(input())
 
for _ in range(t):
    n = int(input())
 
    if n < 4:
        print(-1)
    else:
        ans = [4, 3, 2, 1] + list(range(5, n + 1))
        print(*ans)