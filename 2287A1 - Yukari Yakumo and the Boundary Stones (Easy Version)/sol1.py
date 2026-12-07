#Wrong answer on test 1
t = int(input())
 
for _ in range(t):
    x, y, m = map(int, input().split())
    s = input().strip()
 
    ans = x + y
    balance = 0
    min_balance = 0
 
    for ch in s:
        if ch == '+':
            balance += 1
        else:
            balance -= 1
 
        min_balance = min(min_balance, balance)
        ans = max(ans, x + y + balance - min_balance)
 
    print(ans)