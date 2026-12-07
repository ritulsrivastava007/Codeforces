#Accepted
t = int(input())
 
for _ in range(t):
    x, y, m = map(int, input().split())
    s = input().strip()
 
    n = x + y
    limit = n + m + 2
 
    dp = [-1] * limit
    dp[y] = n
 
    ans = n
 
    for ch in s:
        ndp = [-1] * limit
 
        for i in range(limit):
            u = dp[i]
 
            if u == -1:
                continue
 
            if ch == '+':
                if i >= 1:
                    ndp[i + 1] = max(ndp[i + 1], u + 1)
                elif u >= 1:
                    ndp[1] = max(ndp[1], u)
 
            else:
                if i >= 1:
                    ndp[i - 1] = max(ndp[i - 1], u)
 
                if u - i >= 1:
                    ndp[i] = max(ndp[i], u - 1)
 
        dp = ndp
        ans = max(ans, max(dp))
 
    print(ans)