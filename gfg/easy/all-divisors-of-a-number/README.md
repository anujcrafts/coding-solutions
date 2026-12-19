# All Divisors of Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer **n,** return all the divisors of n in the ascending order.    **Examples:** 

```
Input: n = 20
Output: 1 2 4 5 10 20
Explanation: 20 is completely divisible by 1, 2, 4, 5, 10 and 20.

``` ```
Input: n = 21191
Output: 1 21191
Explanation: As 21191 is a prime number, it has only 2 factors(1 and the number itself).
```

## Solution

**Language:** Python  
**Runtime:** 0.04 s  
**Memory:** N/A  
**Submitted:** 2026-12-19T11:05:00.906Z  

```py
import math


class Solution:

  def getDivisors(self, n):
    small_divisors = []
    large_divisors = []

    for i in range(1, math.isqrt(n) + 1):
      if n % i == 0:
        small_divisors.append(i)
        if i != n // i:
          large_divisors.append(n // i)

    return small_divisors + large_divisors[::-1]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/all-divisors-of-a-number/1)