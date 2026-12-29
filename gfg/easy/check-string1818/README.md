# Check if All Characters Same

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string, check if all its characters are the same or not.

 **Examples:** 

```
Input: s = "geeks"
Output: false
Explanation: The string contains different character 'g', 'e', 'k' and 's'.

``` ```
Input: s = "gggg"
Output: true
Explanation: The string contains only one character 'g'.

```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T11:07:04.932Z  

```py
class Solution:
    def allCharactersSame (self, s):
        # code here
        if len(set(s))==1:
            return True
        return False
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/check-string1818/1)