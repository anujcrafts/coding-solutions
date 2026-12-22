# Sum of n Even Squares

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a single integer **n**, your task is to find the sum of the square of the first n even natural Numbers. 

 **Examples:** 

```
Input: n = 2
Output: 20
Explanation: 22 + 42 = 20

``` ```
Input: n = 3
Output: 56
Explanation: 22 + 42 + 62 = 56 
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-22T08:20:57.008Z  

```py
class Solution:
    def sumSqEven(self, n: int) -> int:
        return (2 * n * (n + 1) * (2 * n + 1)) // 3
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/power-of-pow-even-number5440/1)