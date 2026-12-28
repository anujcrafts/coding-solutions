# Binary Substrings with Corners as 1

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a binary string **s**, count the number of substrings that start and end with 1.

 **Examples:** 

```
Input: s = "1101"
Output: 6
Explanation: There are 6 substrings from the given string. They are "1", "11", "1101", "1", "101", "1".
``` ```
Input: s = "0110"
Output: 3
Explanation: There are 3 substrings from the given string. They are "1", "11", "1".
```

## Solution

**Language:** Python  
**Runtime:** 0.06 s  
**Memory:** N/A  
**Submitted:** 2026-12-28T15:24:28.246Z  

```py
class Solution:
    def binarySubstring(self, s: str) -> int:
        # code here
        one=s.count('1')
        return one*(one+1)//2
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/binary-string-1587115620/1)