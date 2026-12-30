# Sum of Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer matrix **mat[][]**, compute the sum of all its elements.

 **Examples:** 

```
Input: mat[][] = [[1, 0, 1], [-8, 9, -2]]
Output: 1
Explanation: The sum of all elements of the matrix is: (1 + 0 + 1 - 8 + 9 - 2) = 1.
``` ```
Input: mat[][] = [[1, 0, 1, 0, 1], [0, 1, 0, 1, 0], [-1, -1, -1, -1, -1]]
Output: 0
Explanation: The sum of all elements of the matrix is: (1 + 0 + 1 + 0 + 1 + 0 + 1 + 0 + 1 + 0 - 1 - 1 - 1 - 1 - 1) = 0.
```

## Solution

**Language:** Python  
**Runtime:** 0.37 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T15:32:23.280Z  

```py
class Solution:
    def sumOfMatrix(self, mat: list[list[int]]) -> int:
        # code here
        sum=0
        for i in mat:
            for j in i:
                sum+=j
        return sum
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-elements-in-a-matrix2000/1)