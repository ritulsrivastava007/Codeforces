#Wrong answer on test 1

t = int(input())
 
for _ in range(t):
    l, r = map(int, input().split())
 
    if l <= 0 <= r:
        print(0)
    else:
        print(r - l)
        
