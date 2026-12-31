# Last Index of One

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s** consisting only of '0' and '1', find the last index at which '1' occurs. If '1' is not present in the string, return -1.

 **Examples:** 

```
Input: s = "01001"
Output: 4
Explanation: Last index of  1 in given string is 4.

``` ```
Input: s = "0"
Output: -1
Explanation: Since, 1 is not present, so output is -1.
```

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T12:19:43.486Z  

```py
class Solution:
    def lastIndex(self, s: str) -> int:
        # code here
        return s.rfind('1')
        

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/last-index-of-15847/1)