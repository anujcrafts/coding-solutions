# Divisible Numbers

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two integers **x** and **y**. Find the smallest number that is greater than **x** and divisible by **y**.

 **Examples:** 

```
Input: x = 5, y = 3
Output: 6
Explanation: 6 is the smallest number greater than 5 which is divisible by 3.

``` ```
Input: x = 25, y = 13
Output: 26
Explanation: 26 is the smallest number greater than 25 which is divisible by 13.

```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-19T09:29:08.020Z  

```py
class Solution:
    def nextDivisible(self, x, y):
       return x+(y-(x%y))
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/divisible-numbers1521/1)