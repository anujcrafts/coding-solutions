# Check if divisible by 36

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number **s** in the form of a string, check if it is divisible by 36.

 **Examples:** 

```
Input: s = "72"
Output: true
Explanation: The number 72 is divisible by 36.
``` ```
Input: s = "7"
Output: false
Explanation: The number 7 is not divisible by 36.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-24T14:38:56.052Z  

```py
class Solution:
    def checkDivisibleBy36(self, s):
        # code here
      
        if int(s[-2:])%4==0 and sum(map(int,s))%9==0:
            return True
        return False
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/check-if-divisible-by-363149/1)