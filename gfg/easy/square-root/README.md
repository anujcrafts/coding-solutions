# Square Root

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive integer **n,** find the square root of n. If n is not a perfect square, then return the floor value.

Floor value of any number is the greatest Integer which is less than or equal to that number.

 **Examples:** 

```
Input: n = 4
Output: 2
Explanation: Since 4 is a perfect square, its square root is 2.

``` ```
Input: n = 11
Output: 3
Explanation: Since 3² ≤ 11 < 4², the floor of √11 is 3.
``` ```
Input: n = 1
Output: 1
Explanation: 1 is a perfect square, so its square root is 1.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T16:04:46.323Z  

```py
import math
class Solution:
    def floorSqrt(self, n: int) -> int: 
        # code here
        return math.isqrt(n)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/square-root/1)