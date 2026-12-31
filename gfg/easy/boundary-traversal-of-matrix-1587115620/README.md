# Matrix Boundary Traversal

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a matrix **mat[][]**. Return the boundary traversal on the matrix in a clockwise manner starting from the first row of the matrix. **Examples:** 

```
Input: mat[][] = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15,16]]
Output: [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5]
Explanation: The boundary traversal is: [1, 2, 3, 4, 8, 12, 16, 15, 14, 13, 9, 5]

``` ```
Input:mat[][] = [[12, 11, 10, 9], [8, 7, 6, 5], [4, 3, 2, 1]]
Output: [12, 11, 10, 9, 5, 1, 2, 3, 4, 8]
Explanation: The boundary traversal is: [12, 11, 10, 9, 5, 1, 2, 3, 4, 8]
``` ```
Input:mat[][] = [[12, 11], [4, 3]] 
Output: [12, 11, 3, 4]
Explanation: The boundary traversal is: [12, 11, 3, 4]

```

## Solution

**Language:** Python  
**Runtime:** 0.52 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T03:33:45.931Z  

```py
class Solution:
    def boundaryTraversal(self, mat: list[list[int]]) -> list[int]:
        n = len(mat)
        m = len(mat[0])
        ans = []

        # Single row
        if n == 1:
            return mat[0]

        # Single column
        if m == 1:
            return [mat[i][0] for i in range(n)]

        # 1. Top row (left -> right)
        for j in range(m):
            ans.append(mat[0][j])

        # 2. Right column (top -> bottom, excluding top corner)
        for i in range(1, n):
            ans.append(mat[i][m - 1])

        # 3. Bottom row (right -> left, excluding bottom-right corner)
        for j in range(m - 2, -1, -1):
            ans.append(mat[n - 1][j])

        # 4. Left column (bottom -> top, excluding both corners)
        for i in range(n - 2, 0, -1):
            ans.append(mat[i][0])

        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/boundary-traversal-of-matrix-1587115620/1)