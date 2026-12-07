#wrong answer on test 1
t = int(input())
 
for _ in range(t):
    n = int(input())
    s = input()
 
    if s.count(s[0]) == n:
        print(n)
    else:
        print(1)