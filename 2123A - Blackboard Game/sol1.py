#Wrong answer on test 1

t = int(input())
 
for _ in range(t):
    n = int(input())
 
    if n < 4:
        print(-1)
    else:
        ans = list(range(1, n + 1))
        ans[0], ans[1] = ans[1], ans[0]
 
        print(*ans)