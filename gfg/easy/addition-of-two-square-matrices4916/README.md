# Add of 2 Square Matrices

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two square matrices **a[][]** and **b[][]**. Compute the sum of these two matrices and store the result in the matrix a[][] itself.

 **Examples:** 

```
Input: a[][] = [[1, 2], [3, 4]], b[][] = [[4, 3], [2, 1]]
Output: [[5, 5], [5, 5]]
Explanation: The will be: [[5, 5], [5, 5]] on adding the corresponding elements of both matrices.

``` ```
Input: a[][] = [[7, 8], [9, 10]], b[][] = [[1, 2], [3, 4]]
Output: [[8, 10], [12, 14]]
Explanation: The result will be [[8, 10], [12, 14]] after adding the corresponding elements of both matrices. 
```

## Solution

**Language:** Python  
**Runtime:** 0.06 s  
**Memory:** N/A  
**Submitted:** 2026-12-30T15:58:20.850Z  

```py
class Solution:
	def addMat(self, a, b):
		# Code here
		res=[[0]*3 for _ in range(3)]
		for i in range(len(a)):
		    for j in range(len(a)):
		        a[i][j]+=b[i][j]
		for r in res:
		    return r
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/addition-of-two-square-matrices4916/1)