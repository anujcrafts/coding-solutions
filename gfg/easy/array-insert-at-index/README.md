# Array Insert at Index

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr** (0-based index) and two positive integer **index** and **val.** You need to insert an val at given index.

 **Examples:** 

```
Input: arr[] = [1, 2, 3, 4, 5], index = 5, val = 90
Output: 1 2 3 4 5 90
Explanation: 90 is inserted at index 5(0-based indexing). After inserting, array elements are like [1, 2, 3, 4, 5, 90].
``` ```
Input: arr[] = [1, 2, 3, 4, 5], index = 2, val = 90
Output: [1, 2, 90, 3, 4, 5]
Explanation: 90 is inserted at index 2(0-based indexing). After inserting, array elements are like [1, 2, 90, 3, 4, 5].
```

## Solution

**Language:** Python  
**Runtime:** 0.28 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T13:51:12.588Z  

```py
class Solution:
    def insertAtIndex(self, arr, index, val):
        # code here
       arr.insert(index,val)
       return arr
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/array-insert-at-index/1)