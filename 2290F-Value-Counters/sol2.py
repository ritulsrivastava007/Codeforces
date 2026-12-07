#Accepted

import sys
input = sys.stdin.readline

t = int(input())
for _ in range(t):
    n = int(input())
    b = list(map(int, input().split()))

    p = [0] * n
    used = [False] * n
    valid = True

    for i in range(n):
        pos = b[i] + n - i - 1
        if pos < 0 or pos >= n or used[pos]:
            valid = False
            break

        p[pos] = i + 1
        used[pos] = True
    if valid:
        print(*p)
    else:
        print(-1)