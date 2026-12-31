# Elements in Range

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr[]** containing distinct positive integers, and two integers start and end defining a range. Find if the array contains all elements within inclusive range [start, end].

 **Examples :** 

```
Input: start = 2, end = 5, arr[] = [1, 4, 5, 2, 7, 8, 3]
Output: true
Explanation: All integers within the range [2, 5] are 2, 3, 4, and 5, and all of them are present in the array. Therefore, the answer is true for this test case.

``` ```
Input: start = 2, end = 6, arr[] = [1, 4, 5, 2, 7, 8, 3]
Output: false
Explanation: The array does not contain 6; hence, it does not contain all the elements in the range [2, 6]. Therefore, the output is false.

```

## Solution

**Language:** Python  
**Runtime:** 0.05 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T12:23:39.523Z  

```py
class Solution:
    def checkElements(self, start, end, arr):
        arr_set = set(arr)
        return all(num in arr_set for num in range(start, end + 1))
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/elements-in-the-range2834/1)