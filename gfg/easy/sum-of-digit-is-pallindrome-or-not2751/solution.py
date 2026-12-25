class Solution:
    def isDigitSumPalindrome(self, n):
        #code here
        s=0
        a=sum(map(int,str(n)))
        orig=a
        while a>0:
            b=a%10
            s=(s*10)+b
            a=a//10
        if s==orig:
            return True
        return False
            