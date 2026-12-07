#Accepted

import sys
MOD = 998244353

def f(n):
    added = 0
    best = 10**9
    while n >= 4:
        k = n.bit_length() - 1
        p = 1 << k
        candidate = (p << 1) - n + k + added
        best = min(best, candidate)

        added += k + 1
        n = n - p + 2

    if n == 0:
        base = 0
    elif n == 1:
        base = 1
    elif n == 2:
        base = 3
    else:
        base = 2

    return min(best, added + base)

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    t = data[0]
    idx = 1

    ans = []
    for _ in range(t):
        l, r = data[idx], data[idx + 1]
        idx += 2

        total = sum(map(f, range(l, r + 1)))
        ans.append(str(total % MOD))

    sys.stdout.write('\n'.join(ans))

if __name__ == "__main__":
    main()