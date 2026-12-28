# Check for Binary String

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a non-empty sequence of characters **s**, return true if sequence is Binary, else false.

 **Examples:** 

```
Input: s = "101"
Output: true
Explanation: Since string contains only '0' and '1', output is true.

``` ```
Input: s = "75"
Output: false
Explanation: Since string contains digits other than '0' and '1', output is false.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-28T15:07:39.448Z  

```py
class Solution:
    def isBinary(self, s):
        # code here
      for i in s:
          if i!='0' and i!='1':
              return False
      return True
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/check-for-binary/1)