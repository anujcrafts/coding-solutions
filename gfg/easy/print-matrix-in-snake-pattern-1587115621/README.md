# Matrix Snake Pattern

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a matrix **mat[][]** of size **n x n**. Print the elements of the matrix in the snake like pattern depicted below. 

 **Examples :** 

```
Input: n = 3, mat[][] = [[45, 48, 54], [21, 89, 87], [70, 78, 15]]
Output: [45, 48, 54, 87, 89, 21, 70, 78, 15] 
Explanation: Printing it in snake pattern will lead to the output as [45, 48, 54, 87, 89, 21, 70, 78, 15.
``` ```
Input: n = 2, mat[][] = [[1, 2], [3, 4]]
Output: [1, 2, 4, 3] 
Explanation: Printing it in snake pattern will give output as [1, 2, 4, 3].
```

## Solution

**Language:** Python  
**Runtime:** 2.13 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T10:20:19.858Z  

```py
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
                    
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/print-matrix-in-snake-pattern-1587115621/1)