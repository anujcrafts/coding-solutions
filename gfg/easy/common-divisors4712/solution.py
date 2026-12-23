import math as m
class Solution:
    def commDiv(self, a, b):
        # code here 
        g=m.gcd(a,b)
        count=0
        for i in range(1,m.isqrt(g)+1):
            if g%i==0:
                if i*i==g:
                    count+=1
                else:
                    count+=2
        return count