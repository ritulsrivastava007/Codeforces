 
def solve():
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
 
    pref = [0] * (n + 1)
    ans = 0
 
    for i in range(n):
        left = max(0, i - k)
 
        window = pref[i] ^ pref[left]
 
        c = 1 ^ window
 
        pref[i + 1] = pref[i] ^ c
 
        ans ^= (c & (a[i] & 1))
 
    print("Alice" if ans else "Bob")
 
 
t = int(input())
 
for _ in range(t):
    solve()
    