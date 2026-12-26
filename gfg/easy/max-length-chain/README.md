# Sum Except First and Last

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr** of numbers. Return the sum of all the elements except the first and last elements.

 **Examples:** 

```
Input: arr[] = [5, 24, 39, 60, 15, 28, 27, 40, 50, 90]
Output: 283
Explanation: The sum of all the elements except the first and last element is 283.

``` ```
Input: arr[] = [5, 10, 1, 11]
Output: 11
Explanation: The sum of all the elements except the first and last element is 11.

``` ```
Input: arr[] = [5, 10]
Output: 0
Explanation: The sum of all the elements except the first and last element is 0.
```

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T14:03:02.954Z  

```py
class Solution:
    def sumExceptFirstLast(self,arr):
        # code here
        sum=0
        for i in range(1,len(arr)-1):
            sum+=arr[i]
        return sum
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/max-length-chain/1)