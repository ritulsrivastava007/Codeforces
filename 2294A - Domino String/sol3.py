#wrong answer on test 1
t = int(input())
 
for _ in range(t):
    n = int(input())
    s = input()
 
    count = 1
 
    for i in range(1, n):
        if s[i - 1] == s[i]:
            count += 1
        else:
            break
 
    if count == n:
        print(n)
    else:
        print(1)