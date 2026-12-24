# Check if divisible by 5

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number **n** in the form of string, check if the number is divisible by **5**.

 **Examples:** 

```
Input: n = "5"
Output: true
Explanation: 5 is divisible by 5.
``` ```
Input: n = "121"
Output: false
Explanation: 121 is not divisible by 5.
```

 **Constraints:** 1 ≤ n ≤ 105

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-24T14:27:44.959Z  

```py
class Solution:

  def divisibleBy5(self, n):
    return n[-1] in ('0', '5')
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/check-if-divisible-by-52730/1)