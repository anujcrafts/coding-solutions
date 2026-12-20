# House Robber

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two integers **n** and **k**, where there are n houses arranged in a row and each house contains k amount of money, find the maximum amount of money a thief can rob without robbing two adjacent houses. Return the maximum amount of money that can be robbed.

 **Examples:** 

```
Input: n = 5, k = 10
Output: 30
Explanation: The Robber can rob from the first, third and fifth houses which will result in 30.
``` ```
Input: n = 2, k = 12
Output: 12
Explanation: The Robber can only rob from the first or second which will result in 12.

```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-20T15:50:58.902Z  

```py
class Solution:
    def maximizeMoney(self, n: int, k: int) -> int:
        profit=0
        i=1# code here
        while i<=n:
            profit+=k
            i+=2
        return profit
            
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/maximum-money2855/1)