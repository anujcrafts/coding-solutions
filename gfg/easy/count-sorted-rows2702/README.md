# Count Sorted Rows

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a matrix **mat[][]**, count the number of rows that are sorted either in strictly increasing order or strictly decreasing order.

 **Examples:** 

```
Input: mat[][] = [[1, 2, 3], [6, 5, 4], [7, 9, 8]]
Output: 2
Explanation: The first row is sorted in strictly increasing order while the second row is sorted in strictly decreasing order.
``` ```
Input: mat[][] = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Output: 3
Explanation: All the rows are sorted in strictly increasing order.
```

 **Constraints:** 1 ≤ n, m, mat[i][j] ≤ 103

## Solution

**Language:** Python  
**Runtime:** 0.19 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T03:07:44.204Z  

```py
class Solution:
    def sortedCount(self, mat: list[list[int]]) -> int:
        count=0
        for row in mat:
            if all(row[i]>row[i+1]  for i in range(len(row)-1)) or all(row[i]<row[i+1] for i in range(len(row)-1) ):
                count+=1
        return count
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/count-sorted-rows2702/1)