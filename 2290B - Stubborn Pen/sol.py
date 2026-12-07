 
t = int(input())
 
for _ in range(t):
    n = int(input())
    s = input()
 
    ans = 0
    color = 'R'
 
    for ch in s:
        if ch != color:
            ans += 1
            color = ch
 
        color = 'B' if color == 'R' else 'R'
 
    print(ans)
    