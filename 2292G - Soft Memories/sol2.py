#Accepted

import sys
 
def solve():
    input = sys.stdin.readline
 
    m, k = map(int, input().split())
    a = sorted(map(int, input().split()))
 
    pref = [0] * (m + 1)
 
    for i in range(m):
        pref[i + 1] = pref[i] + a[i]
 
    ans = 0
    n = 2
 
    while n <= m:
        half = n // 2
 
        total = (pref[m] - pref[m - half]) - pref[half]
 
        pos = m - half
        size = half
 
        while size > 1:
            h = size // 2
 
            lower = pref[pos + h] - pref[pos]
            upper = pref[pos + size] - pref[pos + h]
 
            total += upper - lower
 
            pos += h
            size = h
 
        score = total - k * (n - 1)
 
        ans = max(ans, score)
        n *= 2
 
    crez = ans
    print(crez)
 
 
t = int(input())
 
for _ in range(t):
    solve()
    