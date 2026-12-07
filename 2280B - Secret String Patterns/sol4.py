#Runtime error on test 1

 
import sys
 
def solve():
    input = sys.stdin.readline
    t = int(input())
 
    for _ in range(t):
        n, _, s = input().split()
        print("YES" if "01" in s else "NO")
 
if __name__ == "__main__":
    solve()
    