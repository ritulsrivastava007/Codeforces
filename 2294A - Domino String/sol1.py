#wrong answer on test 1

t = int(input())
 
for _ in range(t):
    n = int(input())
    s = input()
 
    if len(set(s)) == 1:
        print(n)
    else:
        print(1)
        