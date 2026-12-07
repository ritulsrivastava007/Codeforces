#Accepted

t = int(input())
 
for _ in range(t):
    n = int(input())
    s = input()
 
    count = 1
 
    for i in range(1, n):
        if s[i] == s[0]:
            count += 1
        else:
            break
 
    print(count)
    