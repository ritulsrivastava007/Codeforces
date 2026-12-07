#Accepted

t = int(input())
 
for _ in range(t):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    b = list(map(int, input().split()))
 
    if k % 2 == 0:
        odd_a = sum(x % 2 == 1 for x in a)
        odd_b = sum(x % 2 == 1 for x in b)
 
        print("YES" if odd_b <= odd_a else "NO")
 
    else:
        even_a = sum(x % 2 == 0 for x in a)
        even_b = sum(x % 2 == 0 for x in b)
 
        print("YES" if even_b <= even_a else "NO")
        