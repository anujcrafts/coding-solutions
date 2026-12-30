# Check Identical Matrices

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two square matrices **mat1[][]** and **mat2[][]**, determine whether the matrices are identical or not.

 **Examples:** 

```
Input: mat1[][] = [[1, 2], [3, 4]], mat2[][] = [[1, 2], [3, 4]]
Output: true
Explanation: Both the matrices are identical, so the answer is 1.
``` ```
Input: mat1[][] = [[1, 2], [3, 4], mat2[][] = [[1, 2], [3, 2]]
Output: false
Explanation: Both the matrices are not identical, So, answer is 0.
```

## Solution

**Language:** Python  
**Runtime:** 0.28 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T16:41:02.605Z  

```py
class Solution:
    def identicalMat(self, mat1, mat2):
        # code here
        for i in range(len(mat1)):
            for j in range(len(mat1[0])):
                if mat1[i][j]!=mat2[i][j]:
                    return False
        return True
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/identical-matrices1042/1)