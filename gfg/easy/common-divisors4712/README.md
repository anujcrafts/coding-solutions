# Common Divisors

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two positive integers **a** and **b**, return the count of all positive integers that are divisors of both a and b. **Examples:** 

```
Input: a = 12, b = 24
Output: 6 
Explanation:The common divisors of 12 and 24 are 1, 2, 3, 4, 6, and 12. Hence, the answer is 6.

``` ```
Input: a = 3, b = 17
Output: 1
Explanation: The only common divisor of 3 and 17 is 1. Hence, the answer is 1.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T03:12:29.046Z  

```py
import math as m
class Solution:
    def commDiv(self, a, b):
        # code here 
        g=m.gcd(a,b)
        count=0
        for i in range(1,m.isqrt(g)+1):
            if g%i==0:
                if i*i==g:
                    count+=1
                else:
                    count+=2
        return count
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/common-divisors4712/1)