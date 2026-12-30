class Solution:
    def sumOfMatrix(self, mat: list[list[int]]) -> int:
        # code here
        sum=0
        for i in mat:
            for j in i:
                sum+=j
        return sum