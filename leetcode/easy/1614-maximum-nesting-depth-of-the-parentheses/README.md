# Maximum Nesting Depth of the Parentheses

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a **valid parentheses string** `s`, return the **nesting depth** of `s`. The nesting depth is the **maximum** number of nested parentheses.

 

Original
Python
 **Example 1:** 

 **Input:** 
s = "(1+(2*3)+((8)/4))+1"

 **Output:** 3

 **Explanation:** 

Digit 8 is inside of 3 nested parentheses in the string.

 **Example 2:** 

 **Input:** 
s = "(1)+((2))+(((3)))"

 **Output:** 3

 **Explanation:** 

Digit 3 is inside of 3 nested parentheses in the string.

 **Example 3:** 

 **Input:** 
s = "()(())((()()))"

 **Output:** 3

 

 **Constraints:** 

- `1 <= s.length <= 100`
- `s` consists of digits `0-9` and characters `'+'`, `'-'`, `'*'`, `'/'`, `'('`, and `')'`.
- It is guaranteed that parentheses expression `s` is a VPS.

## Solution

**Language:** Python  
**Runtime:** 0 ms (beats 100.00%)  
**Memory:** 12 MB (beats 93.33%)  
**Submitted:** 2026-12-30T03:29:18.963Z  

```py
class Solution(object):
    def maxDepth(self, s):
        """
        :type s: str
        :rtype: int
        """
        count = 0
        ans = 0

        for ch in s:
            if ch == '(':
                count += 1
                ans = max(ans, count)

            elif ch == ')':
                count -= 1

        return ans
```

---

[View on LeetCode](https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses/)