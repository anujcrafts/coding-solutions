# Numbers with Floor kth Root as n

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two integers **n** and **k**, determine how many integers x satisfy the condition that the integral part (floor value) of the **kth** root of x is n.

 **Examples:** 

```
Input: n = 3, k = 2
Output: 7
Explanation: 9, 10, 11, 12, 13, 14, 15 have 3 as integral part of there square root.
``` ```
Input: n = 2, k = 3
Output: 19
Explanation: 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26 have 2 as integral part of there cube root.
```

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-19T10:02:50.379Z  

```py
class Solution:
    def integralRoot(self, n: int, k: int) -> int:
        return (n + 1) ** k - n ** k
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/akaashs-assignment0828/1)