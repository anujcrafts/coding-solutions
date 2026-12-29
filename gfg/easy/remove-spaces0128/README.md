# Remove Spaces

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s**, remove all the spaces from the string and return the modified string.

 **Examples:** 

```
Input: s = "g eeks for ge eks"
Output: "geeksforgeeks"
Explanation: All space characters are removed from the given string while preserving the order of the remaining characters, resulting in the final string "geeksforgeeks".

``` ```
Input: s = "abc d "
Output: "abcd"
Explanation: All space characters are removed from the given string while preserving the order of the remaining characters, resulting in the final string "abcd".
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T03:21:03.102Z  

```py
class Solution:
    def removeSpaces(self, s):
        # code here
        return s.replace(" ","")
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/remove-spaces0128/1)