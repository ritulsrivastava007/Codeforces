#Wrong answer on test 1

t = int(input())
 
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
 
    even_a = sum(x % 2 == 0 for x in a)
    even_b = sum(x % 2 == 0 for x in b)
 
    if k % 2 == 0:
        print("YES" if even_a == even_b else "NO")
    else:
        print("YES" if even_a >= even_b else "NO")
        