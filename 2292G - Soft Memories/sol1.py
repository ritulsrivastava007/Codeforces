#Wrong answer on test 1

import sys
 
def solve():
    input = sys.stdin.readline
 
    m, k = map(int, input().split())
    a = sorted(map(int, input().split()))
 
    pref = [0] * (m + 1)
 
    for i in range(m):
        pref[i + 1] = pref[i] + a[i]
 
    ans = 0
    n = 1
 
    while n <= m:
        start = m - n
        pos = start
        size = n
        total = 0
 
        while size > 1:
            half = size // 2
 
            lower = pref[pos + half] - pref[pos]
            upper = pref[pos + size] - pref[pos + half]
 
            total += upper - lower
 
            pos += half
            size = half
 
        score = total - k * (n - 1)
 
        ans = max(ans, score)
        n *= 2
 
    crez = ans
    print(crez)
 
 
t = int(input())
 
for _ in range(t):
    solve()
    