#Time limit exceeded on test 4

import sys

MOD = 998244353
INF = 10**9
def get_f(n):
    added = 0
    best = INF
    while n >= 4:
        k = n.bit_length() - 1
        p = 1 << k
        cost = (p << 1) - n + k + added

        if cost < best:
            best = cost
        if n >= (p << 1) - 2:
            return best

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
        l = data[idx]
        r = data[idx + 1]
        idx += 2

        total = 0
        for n in range(l, r + 1):
            total += get_f(n)

        ans.append(str(total % MOD))
    sys.stdout.write("\n".join(ans))

if __name__ == "__main__":
    main()