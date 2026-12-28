t = int(input())

while t > 0:
    x, y, z = map(int, input().split())
    # Your code goes here
  
    total=(x*5)+(y*10)
    print(total//z)
    t -= 1