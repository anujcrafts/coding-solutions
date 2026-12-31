# Squares in Matrix

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a **m** x **n** matrix, count the number of squares in the matrix.

 **Examples:** 

```
Input: m = 2, n = 2
Output: 5
Explanation: There are a total of 5 squares in a 2 *2 matrix. Four 1* 1 squares and one 2*2 square.
``` ```
Input: m = 4, n = 3
Output: 20
Explanation: There are a total of 20 squares in a 4*3 matrix. 
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T02:58:26.483Z  

```py
class Solution:

    def squaresInMatrix(self, m: int, n: int) -> int:
        ''' code here '''
        total=0
        for i in range(min(m,n)):
            total+=(m-i)*(n-i)
        return total
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/squares-in-a-matrix5716/1)