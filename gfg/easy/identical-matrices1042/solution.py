class Solution:
    def identicalMat(self, mat1, mat2):
        # code here
        for i in range(len(mat1)):
            for j in range(len(mat1[0])):
                if mat1[i][j]!=mat2[i][j]:
                    return False
        return True