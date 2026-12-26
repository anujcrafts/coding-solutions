# Array End Insert

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr[]** that is not completely filled and a value **val**, you have to insert the value at the end of the array.

 **Examples :** 

```
Input: arr[] = [1, 2, 3, 4, 5], val = 90
Output: [1, 2, 3, 4, 5, 90]
Explanation: After inserting 90 at the end, we have array elements as 1 2 3 4 5 90.
``` ```
Input: arr[] = [1, 2, 3], val = 50
Output: [1, 2, 3, 50]
Explanation: After inserting 50 at the end, we have array elements as 1 2 3 50.

```

## Solution

**Language:** Python  
**Runtime:** 0.01 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T14:06:32.715Z  

```py
class Solution:
    def insertAtEnd(self, arr, val):
       # code here
      arr.insert(len(arr), val)
      return arr
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/array-insert-at-end/1)