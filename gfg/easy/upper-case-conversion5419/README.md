# Capitalize First Letter of Words

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s**, convert the first letter of each word in the string to uppercase. 

 **Examples:** 

```
Input: s = "gEEKs"
Output: "GEEKs"

``` ```
Input: s = "i love programming"
Output: "I Love Programming"

```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T07:45:47.525Z  

```py
class Solution:
    def convert(self, s: str) -> str:
        # code here
        s=s.title()
        return s
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/upper-case-conversion5419/1)