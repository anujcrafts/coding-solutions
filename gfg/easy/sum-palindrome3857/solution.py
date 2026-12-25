class Solution:
    def isSumPalindrome (self, n):
        # code here 
        for i in range(6):
            s=str(n)
            rev=s[::-1]
            if s==rev:
                return n
            n=n+int(rev)
        return -1