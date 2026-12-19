import math as m
class Solution:
    def countFactors(self, n: int) -> int:
        # code here
        count=0
        for i in range(1,m.isqrt(n)+1):
            if n%i==0:
               if i==n//i:
                   count+=1
               else:
                   count+=2
        return count