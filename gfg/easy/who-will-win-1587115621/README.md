# Binary Search

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a sorted array **arr[]** of distinct integers and an integer **k**, return the 0-based index of k if it is present in the array. Otherwise, return -1.

 **Examples:** 

```
Input: arr[] = [1, 2, 3, 4, 6], k = 6
Output: 4
Explanation: 6 is present at index 4.
``` ```
Input: arr[] = [1, 2, 4, 5, 6], k = 3
Output: -1
Explanation: 3 is not present in the array.
```

## Solution

**Language:** Python  
**Runtime:** 0.08 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T11:42:56.154Z  

```py
class Solution:
    def binarySearch(self, arr: list[int], k: int) -> int:
        # code here
        for i in range(len(arr)):
            if arr[i]==k:
                return i
        return -1
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/who-will-win-1587115621/1)