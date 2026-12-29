# Remove Vowels

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s**. Your task is to remove the vowels from the string.

 **Examples:** 

```
Input: s = "welcome to geeksforgeeks"
Output: "wlcm t gksfrgks"
Explanation: Vowels were ignored only consonents were returned in the same order.
``` ```
Input: s = "what is your name ?"
Output: wht s yr nm ?
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T03:54:43.775Z  

```py
class Solution:
    def removeVowels(self, s):
        # code here
        vowel="aeiou"
        for ch in vowel:
            s=s.replace(ch,"")
        return s
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/remove-vowels-from-string1446/1)