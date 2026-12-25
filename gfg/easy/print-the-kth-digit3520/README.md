# Find k-th Digit

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given numbers **a**,  **b** and **k**, find kth digit from right of **ab**.

 **Examples:** 

```
Input: a = 3, b = 3, k = 1
Output: 7
Explanation: 33 = 27 and 1st digit from right is 7
``` ```
Input: a = 5, b = 2, k = 2
Output: 2
Explanation: 52 = 25 and second digit from right is 2.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T12:45:24.472Z  

```py
class Solution:
    def kthDigit(self, a, b, k):
        # code here
        c=a**b
        for i in range(1,k+1):
            s=c%10
            c=c//10
        return s
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/print-the-kth-digit3520/1)