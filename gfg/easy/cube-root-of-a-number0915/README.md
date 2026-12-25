# Cube Root

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number **n**, find the floor of cube root of n.

 **Examples:** 

```
Input: n = 3
Output: 1
Explanation: Cube root of 3 is 1.442 = 1
``` ```
Input: n = 8
Output: 2
Explanation: Cube root of 8 is 2
```

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T13:27:49.198Z  

```py
class Solution:
    def cubeRoot(self, n: int) -> int:
        # code here
        ans=int(n**(1/3))
        if (ans+1)**3<=n:
            return ans+1
        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/cube-root-of-a-number0915/1)