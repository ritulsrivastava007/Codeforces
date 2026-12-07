#time limit exceeded on test 4
t = int(input())
 
for _ in range(t):
    n = int(input())
    s = input()
 
    queue = [s]
    visited = {s}
    minimum = n
 
    while queue:
        current = queue.pop(0)
        minimum = min(minimum, len(current))
 
        for i in range(len(current) - 1):
            if current[i] != current[i + 1]:
                new_s = current[:i + 1] + current[i + 2:]
 
                if new_s not in visited:
                    visited.add(new_s)
                    queue.append(new_s)
 
    print(minimum)