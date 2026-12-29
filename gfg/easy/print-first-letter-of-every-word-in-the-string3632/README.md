# First Letter of Every Word

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s**, create a string with the first letter of every word in the string. The string **s** contains lower case English alphabets and its words have a single space between them. 

 **Examples:** 

```
Input: s = "geeks for geeks"
Output: "gfg"
Explanation: 
First word starts at index 0, take 'g' 
After first space, next word starts with 'f'
After second space, next word starts with 'g'
``` ```
Input: s = "bad is good"
Output: "big"
```

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T07:48:58.235Z  

```py
class Solution:

    def firstAlphabet(self, s: str) -> str:
        ''' code here '''
        return "".join(word[0] for word in s.split())
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/print-first-letter-of-every-word-in-the-string3632/1)