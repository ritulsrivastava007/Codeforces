#Runtime errors on test 1

t = int(input())
 
for _ in range(t):
    n, _, s = input().split()
 
    if "01" in s:
        print("YES")
    else:
        print("NO")
        