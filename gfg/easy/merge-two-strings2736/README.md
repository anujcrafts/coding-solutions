# Alternate Merge Two Strings

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two strings **s1** and **s2**, merge them alternatively i.e. the first character of s1 then the first character of s2 and so on till the strings end. **Note:**  Add the whole string if other string is empty.

 **Examples:** 

```
Input: s1 = "Hello", s2 = "Bye"
Output: "HBeylelo"
Explanation: The characters of both the given strings are arranged alternatively.

``` ```
Input: s1 = "abc", s2 = "def"
Output: "adbecf"
Explanation: The characters of both the given strings are arranged alternatively.

```

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T08:05:00.333Z  

```py
class Solution:
    def merge(self, s1: str, s2: str) -> str:
        # code here
        ans=""
        for i in range(max(len(s1),len(s2))):
            if i<len(s1):
                ans+=s1[i]
            if i<len(s2):
                ans+=s2[i]
        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/merge-two-strings2736/1)