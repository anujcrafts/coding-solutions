# Number of Factors

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Find the number of factors for a given integer **n**.   **Examples:** 

```
Input: n = 5
Output: 2
Explanation: 5 has 2 factors 1 and 5
``` ```
Input: n = 25
Output: 3
Explanation: 25 has 3 factors 1, 5, 25
```

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-19T11:13:45.096Z  

```py
import math as m
class Solution:
    def countFactors(self, n: int) -> int:
        # code here
        count=0
        for i in range(1,m.isqrt(n)+1):
            if n%i==0:
               if i==n//i:
                   count+=1
               else:
                   count+=2
        return count
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/number-of-factors1435/1)