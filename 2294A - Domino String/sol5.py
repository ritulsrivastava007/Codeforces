#wrong answer on test2
t = int(input())
 
for _ in range(t):
    n = int(input())
    s = input()
 
    if len(set(s)) == 1:
        print(n)
    elif s[0] == s[1]:
        print(2)
    else:
        print(1)