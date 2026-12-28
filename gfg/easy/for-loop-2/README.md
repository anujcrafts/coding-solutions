# Even Positioned Characters in a String

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s**, return a string containing all characters present at even indices (0, 2, 4,...). The characters must appear in the same order as in the original string.

 **Examples:** 

```
Input: s = "Geeks"
Output: Ges
Explanation: The characters at even indices 0, 2 and 4 are G, e and s, respectively.
``` ```
Input: s = "DoctorPhenomenal"
Output: DcoPeoea
Explanation: The characters at even indices are collected in their original order.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-28T14:38:56.085Z  

```py
class Solution:
    def getEvenCharacters(self, s: str) -> str:
        return s[::2]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/for-loop-2/1)