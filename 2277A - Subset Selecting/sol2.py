#Accepted
 
t = int(input())
 
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
 
    freq = [0] * (n + 1)
 
    for x in a:
        freq[x] += 1
 
    available = 0
    ans = 0
 
    for i in range(n + 1):
        available += freq[i]
 
        if freq[i] == 0 or available < k:
            break
 
        available -= k
        ans += 1
 
    print(ans)
    
