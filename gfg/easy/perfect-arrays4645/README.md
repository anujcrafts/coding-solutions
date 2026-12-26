# Palindrome Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr[]**, the task is to find whether the **arr** is palindrome or not.  An array is said to be palindrome if its reverse array matches the original array. 

 **Examples:** 

```
Input: arr = [1, 2, 3, 2, 1]
Output: true
Explanation: If we reverse, we get [1, 2, 3, 2, 1] which is the same as before. So, the answer is true.

``` ```
Input: arr = [1, 2, 3, 4, 5]
Output: false
Explanation: If we reverse it, we get [5, 4, 3, 2, 1] which is the not same as before. So, the answer false.
```

## Solution

**Language:** Python  
**Runtime:** 0.44 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T14:10:51.730Z  

```py
class Solution:
    def isPalindrome(self, arr):
        # code here
        if arr==arr[::-1]:
            return True
        return False

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/perfect-arrays4645/1)