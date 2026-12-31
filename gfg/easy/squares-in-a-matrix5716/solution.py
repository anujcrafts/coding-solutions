class Solution:

    def squaresInMatrix(self, m: int, n: int) -> int:
        ''' code here '''
        total=0
        for i in range(min(m,n)):
            total+=(m-i)*(n-i)
        return total