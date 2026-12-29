# Delete Alternate Characters

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s** as input. Delete the characters at odd indices of the string and return the modified string. **Examples :** 

```
Input: s = "Geeks"
Output: "Ges" 
Explanation: Deleted "e" at index 1 and "k" at index 3.

``` ```
Input: s = "GeeksforGeeks"
Output: "GesoGes"
Explanation: Deleted e, k, f, r, e, k at index 1, 3, 5, 7, 9, 11.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-29T10:59:17.497Z  

```py
class Solution:
    def delAlternate (self, s):
        # code here 
      
        return s[::2]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/java-delete-alternate-characters4036/1)