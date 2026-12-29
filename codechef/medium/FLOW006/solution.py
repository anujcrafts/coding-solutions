t = int(input())

for _ in range(t):
    n = input().strip()
    print(sum(int(digit) for digit in n))