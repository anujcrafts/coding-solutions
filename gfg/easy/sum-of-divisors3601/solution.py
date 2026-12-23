import math as m
class Solution:
    def divSum (self, n):
        # code here 
        sum=1
        for i in range(2,m.isqrt(n)+1):
            if n%i==0:
                sum+=i
                if i*i!=n:
                    sum+=n//i
        return sum