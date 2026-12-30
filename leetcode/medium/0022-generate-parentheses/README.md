# Generate Parentheses

![Difficulty](https://img.shields.io/badge/Difficulty-Medium-yellow)

## Problem

Given `n` pairs of parentheses, write a function to *generate all combinations of well-formed parentheses*.

 

Original
Python
 **Example 1:** 

```
Input:
n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]

```

 **Example 2:** 

```
Input:
n = 1
Output: ["()"]

```

 

 **Constraints:** 

- `1 <= n <= 8`

## Solution

**Language:** Python  
**Runtime:** 1 ms (beats 85.07%)  
**Memory:** 12.6 MB (beats 16.82%)  
**Submitted:** 2026-12-30T03:38:19.401Z  

```py
class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res = []

        def backtrack(current, open_count, close_count):
            if len(current) == 2 * n:
                res.append(current)
                return

            if open_count < n:
                backtrack(current + "(", open_count + 1, close_count)

            if close_count < open_count:
                backtrack(current + ")", open_count, close_count + 1)

        backtrack("", 0, 0)
        return res
```

---

[View on LeetCode](https://leetcode.com/problems/generate-parentheses/)