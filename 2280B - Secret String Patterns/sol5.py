#Accepted

t = int(input())
 
for _ in range(t):
    n = int(input())
 
    print("? 1", n, flush=True)
    total = int(input())
 
    if total == 0 or total == n:
        print("! NO", flush=True)
        continue
 
    print("? 1", total, flush=True)
    first = int(input())
 
    if first == total:
        print("! NO", flush=True)
    else:
        print("! YES", flush=True)
        