class Solution:
    def snakePattern(self, matrix): 
       # code here 
        n=len(matrix)
        ans=[]
        for i in range(n):
            if i%2==0:
                for j in range(n):
                    ans.append( matrix[i][j])
            else:
                for j in range(n-1,-1,-1):
                    ans.append(matrix[i][j])
        return ans
                    