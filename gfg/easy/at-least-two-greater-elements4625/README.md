# At Least Two Greater

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array arr[] of distinct elements, return all elements that have at least two greater elements in the array. Return these elements in ascending order.

 **Examples:** 

```
Input: arr[] = [2, 8, 7, 1, 5]
Output: [1, 2, 5] 
Explanation: Here we return an array contains 1, 2, 5 as all of these have at least two greater elements in the given array.
``` ```
Input: arr[] = [7, -2, 3, 4, 9, -1]
Output: [-2, -1, 3, 4]
Explanation: Here we return an array contains -2, -1, 3, 4 as all of these have at least two greater elements.
```

## Solution

**Language:** Python  
**Runtime:** 0.35 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T14:01:32.804Z  

```py
class Solution:
    def findElements(self,arr):
        # code here
        arr.sort()
        return arr[:-2]

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/at-least-two-greater-elements4625/1)