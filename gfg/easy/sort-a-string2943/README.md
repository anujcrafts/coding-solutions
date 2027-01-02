# Sort String

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string consisting of lowercase letters, arrange all its letters in ascending order. 

 **Examples:** 

```
Input: s = "edcab"
Output: "abcde"
Explanation: characters are in ascending order in "abcde".

``` ```
Input: s = "xzy"
Output: "xyz"
Explanation: characters are in ascending order in "xyz".
```

## Solution

**Language:** Python  
**Runtime:** 0.22 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T14:03:54.254Z  

```py
class Solution:
    def sortString(self, s: str) -> str:
        # code here
        res=''.join(sorted(s))
        return res    
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sort-a-string2943/1)