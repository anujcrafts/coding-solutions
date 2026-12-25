# Check Perfect Square

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive integer **n**, return true if it is a perfect square, otherwise return false. A number is called a perfect square if it can be written in the form a × a, where a is an integer.

 **Examples:** 

```
Input: n = 35
Output: false 
Explanation: 35 is not a perfect square.
``` ```
Input: n = 49
Output: true
Explanation: 49 is a perfect square (7 * 7 = 49).
```

 **Constraints:** 1 ≤ n ≤ 105

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T13:39:03.939Z  

```py
import math
class Solution:
    def isPerfectSquare(self, n: int) -> bool:
        # code here
        r=math.isqrt(n)
        if r*r==n:
            return True
        return False
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/check-perfect-square5253/1)