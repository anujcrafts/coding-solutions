# Check Palindrome Ignoring Case

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s** consisting only of English alphabets, check whether it is a palindrome or not, ignoring the case of the letters. A string is a palindrome if it reads the same forward and backward when case differences are ignored.

Return true if s is a palindrome, otherwise return false.

 **Examples:** 

```
Input: s = "Hello"
Output: false
Explanation: Hello is not equal to olleH so it's not a palindrome.
``` ```
Input: s = "TenEt"
Output: true
Explanation: TenEt == tEneT as we are ignoring the case.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T03:58:50.670Z  

```py
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # code here
        s=s.lower()
        return s==s[::-1]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/check-palindrome--141628/1)