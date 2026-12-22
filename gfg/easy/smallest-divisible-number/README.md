# Smallest Divisible by 1 to n

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number n, find an integer denoting the smallest number evenly divisible by each number from 1 to n.

 **Examples:** 

```
Input: n = 3
Output: 6
Explanation: 6 is the smallest number divisible by 1, 2 and 3.
``` ```
Input: n = 6
Output: 60
Explanation: 60 is the smallest number divisible by all from 1 to 6.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-22T08:52:44.081Z  

```py
import math


class Solution:

  def getSmallestDivNum(self, n):
    result = 1
    for i in range(1, n + 1):
      result = (result * i) // math.gcd(result, i)
    return result
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/smallest-divisible-number/1)