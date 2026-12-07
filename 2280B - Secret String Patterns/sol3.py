#Idleness limit exceeded on test 1
 
import sys
 
input = sys.stdin.readline
 
t = int(input())
 
for _ in range(t):
    data = input().split()
 
    n = int(data[0])
    s = data[-1]
 
    print("YES" if "01" in s else "NO")
