# Sum of Odd Squares

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a single integer **n**, your task is to find the sum of the square of the first **n** odd natural Numbers. **Examples:** 

```
Input: 2
Output: 10
Explanation: 12 + 32 = 10 
``` ```
Input: 3
Output: 35
Explanation: 12 + 32 + 52 = 35  
```

 **Constraints:** 1 ≤ n ≤ 800

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-22T08:24:44.140Z  

```py
class Solution:
    def sumofodd(self, n: int) -> int:
        # code here
        return (n*(2*n-1)*(2*n+1))//3
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/power-of-pow-odd-numbers1103/1)