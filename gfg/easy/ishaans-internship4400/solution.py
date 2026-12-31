class Solution:

    def getCandidate(self, n, k):
        """ code here """
        ans=1
        while n>=k:
            n//=k
            ans*=k
        return ans
            