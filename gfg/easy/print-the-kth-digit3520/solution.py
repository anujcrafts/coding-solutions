class Solution:
    def kthDigit(self, a, b, k):
        # code here
        c=a**b
        for i in range(1,k+1):
            s=c%10
            c=c//10
        return s