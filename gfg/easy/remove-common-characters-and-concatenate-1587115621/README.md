# Remove Common and Concat

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two strings, **s1** and **s2**. Remove all characters that are common in both strings and then combine the remaining characters from each string to form a new string.

- The characters that are not shared between the two strings should appear in the result in the same order as they appear in their respective original strings.
- If no characters are left after removing the common characters, return "-1"

 **Examples:** 

```
Input: s1 = "aacdb", s2 = "gafd"
Output: "cbgf"
Explanation: The common characters of s1 and s2 are: a,d. The uncommon characters of s1 and s2 are c, b, g and f. Thus the modified string with uncommon characters concatenated is cbgf.

``` ```
Input: s1 = "abcs", s2 = "cxzca"
Output: "bsxz"
Explanation: The common characters of s1 and s2 are: a,c. The uncommon characters of s1 and s2 are b,s,x and z. Thus the modified string with uncommon characters concatenated is bsxz.
```

## Solution

**Language:** Python  
**Runtime:** 0.09 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T03:32:45.322Z  

```py
class Solution:
    def concatenatedString(self, s1: str, s2: str) -> str:
        # code here
        common=set(s1)&set(s2)
        result=''.join(ch for ch in s1+s2 if ch not in common)
        return result if result else -1
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/remove-common-characters-and-concatenate-1587115621/1)