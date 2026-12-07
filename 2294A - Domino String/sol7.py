#wrong answer on test 2

t = int(input())
 
for _ in range(t):
    n = int(input())
    s = input()
 
    minimum = n
 
    for i in range(1, n):
        if s[i - 1] != s[i]:
            minimum = 2 if s[0] == s[1] else 1
            break
 
    print(minimum)
