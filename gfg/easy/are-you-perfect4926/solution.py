import math as m
class Solution:
    def squareDifference(self,n):
        #code here
        root=m.isqrt(n)
        lower_sq=root*root
        upper_sq=(root+1)*(root+1)
        low_diff=n-lower_sq
        up_diff=upper_sq-n
        if low_diff<=up_diff:
            return [lower_sq, low_diff]
        return [upper_sq, up_diff]