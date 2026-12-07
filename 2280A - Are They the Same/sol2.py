#Wrong asnwer on test 1

t = int(input())
 
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
 
    if k % 2 == 0:
        if sum(x % 2 == 0 for x in a) == sum(x % 2 == 0 for x in b):
            print("YES")
        else:
            print("NO")
    else:
        print("YES")
        