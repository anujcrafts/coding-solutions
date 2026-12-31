class Solution:
    def sortedCount(self, mat: list[list[int]]) -> int:
        count=0
        for row in mat:
            if all(row[i]>row[i+1]  for i in range(len(row)-1)) or all(row[i]<row[i+1] for i in range(len(row)-1) ):
                count+=1
        return count