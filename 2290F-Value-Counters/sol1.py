#Wrong answer on test 1

t = int(input())

for _ in range(t):
    n = int(input())
    b = list(map(int, input().split()))
    p = [0] * n
    used = [False] * n

    valid = True
    for i in range(n):
        pos = b[i] + n - i - 1
        if pos < 1 or pos > n or used[pos - 1]:
            valid = False
            break

        p[pos - 1] = i + 1
        used[pos - 1] = True
    if valid:
        print(*p)
    else:
        print(-1)