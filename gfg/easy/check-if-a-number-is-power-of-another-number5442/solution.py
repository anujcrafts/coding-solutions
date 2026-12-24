import math
class Solution:
    def isPower(self, x: int, y: int) -> bool:
        # code here
        if x==1:
            return y==1
        if y==1:
            return True
        res=round(math.log(y,x))
        return x**res==y