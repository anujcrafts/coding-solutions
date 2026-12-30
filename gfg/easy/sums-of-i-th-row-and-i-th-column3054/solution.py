class Solution:
    def sumOfRowCol(self,mat):
        #code here
        n=len(mat)
        m=len(mat[0])
        for i in range(min(n,m)):
            row_sum=sum(mat[i])
            col_sum=sum(mat[r][i] for r in range(n))
            if row_sum!=col_sum:
               return False
        return True