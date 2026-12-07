#Accepted 

t = int(input())
 
for _ in range(t):
    l, r = map(int, input().split())
 
    if r < 0 or l > 0:
        print(r - l)
    else:
        m = min(r, -l)
        print(max(0, r - l - 2 * m - 1))
        