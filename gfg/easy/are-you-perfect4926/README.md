# Nearest Perfect Square

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer **n**, determine the **nearest perfect square** and compute the **absolute difference** between n and that perfect square."

 **Examples:** 

```
Input: n = 25
Output: [25, 0]
Explanation: Since 25 is a perfect square, it is the closest perfect square to itself and absolute difference is 25 - 25 = 0
``` ```
Input: n = 86
Output: [81, 5]
Explanation:The closest perfect square to 86 is 81.Thus, the absolute difference between them is 86 - 81 = 5.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-19T09:20:41.460Z  

```py
import math as m
class Solution:
    def squareDifference(self,n):
        #code here
        root=m.isqrt(n)
        lower_sq=root*root
        upper_sq=(root+1)*(root+1)
        low_diff=n-lower_sq
        up_diff=upper_sq-n
        if low_diff<=up_diff:
            return [lower_sq, low_diff]
        return [upper_sq, up_diff]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/are-you-perfect4926/1)