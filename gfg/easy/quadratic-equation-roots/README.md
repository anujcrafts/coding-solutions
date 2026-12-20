# Quadratic Equation Roots

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a quadratic equation **ax2 + bx + c = 0**, find its roots. If the equation has real roots, then return floor value of each root in decreasing order, If the roots are imaginary return **-1**, the driver code will print **Imaginary**.

 **Examples:** 

```
Input: a = 1, b = -2, c = 1
Output: [1, 1]
Explanation: Roots of equation x2-2x+1 are 1 and 1.
``` ```
Input: a = 1, b = -7, c = 12
Output: [4, 3]
Explanation: Roots of equation x2 - 7x + 12 are 4 and 3.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-20T15:34:22.862Z  

```py
import math


class Solution:

  def quadraticRoots(self, a, b, c):
    d = (b * b) - (4 * a * c)

    if d < 0:
      return [-1]

    sqrt_d = math.sqrt(d)
    x1 = math.floor((-b + sqrt_d) / (2 * a))
    x2 = math.floor((-b - sqrt_d) / (2 * a))

    return [max(x1, x2), min(x1, x2)]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/quadratic-equation-roots/1)