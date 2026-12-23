# Closest to n and Divisible by m

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two integers **n** and **m** (m != 0), find the number closest to n that is divisible by m. If there is more than one such number, return the one with the maximum absolute value.

 **Examples :** 

```
Input: n = 13, m = 4
Output: 12
Explanation: 12 is the Closest Number to 13 which is divisible by 4.
``` ```
Input: n = -15, m = 6
Output: -18
Explanation: Both -12 and -18 are closest to -15 and divisible by 6, but -18 has the maximum absolute value. So, output is -18.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T02:56:51.988Z  

```py
class Solution:
    def closestNumber(self, n: int, m: int) -> int:
        # Truncate division toward zero so n1 is the multiple closer to zero
        q = int(n / m)

        # 1st possible closest number
        n1 = m * q

        # 2nd possible closest number (further from zero)
        if n * m > 0:
            n2 = m * (q + 1)
        else:
            n2 = m * (q - 1)

        # Return n1 only if it is strictly closer; on a tie, n2 has the larger |value|
        if abs(n - n1) < abs(n - n2):
            return n1
        return n2
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/closest-number5728/1)