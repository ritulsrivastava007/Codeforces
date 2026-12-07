#wrong answer on test 1
t = int(input())
 
for _ in range(t):
    x = int(input())
 
    ans = x
 
    for i in range(1, x + 1):
        damage = 0
        moves = i
 
        for j in range(1, i + 1):
            damage += j
            moves += 1
 
            if damage >= x:
                break
 
        if damage >= x:
            ans = min(ans, moves)
 
    print(ans)
