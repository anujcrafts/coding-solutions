t = int(input())

for _ in range(t):
    x, y = map(int, input().split())
    if y <= x:
        print(y)
    else:
        print(x + (y - x) * 2)