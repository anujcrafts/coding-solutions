import math
class Solution:
    def isPerfectSquare(self, n: int) -> bool:
        # code here
        r=math.isqrt(n)
        if r*r==n:
            return True
        return False