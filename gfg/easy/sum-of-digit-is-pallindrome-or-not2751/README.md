# Palindrome Digit Sum

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number  **n**. Return **true** if the digit sum(or sum of digits) of n is a Palindrome number otherwise **false**. A Palindrome number is a number that stays the same when reversed

 **Examples:** 

```
Input: n = 56
Output: true
Explanation: The digit sum of 56 is 5+6 = 11. Since, 11 is a palindrome number.Thus, answer is true.
``` ```
Input: n = 98
Output: false
Explanation: The digit sum of 98 is 9+8 = 17. Since 17 is not a palindrome,thus, answer is false.
```

 **Constraints:** 1 ≤ n ≤ 109

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T12:24:45.538Z  

```py
class Solution:
    def isDigitSumPalindrome(self, n):
        #code here
        s=0
        a=sum(map(int,str(n)))
        orig=a
        while a>0:
            b=a%10
            s=(s*10)+b
            a=a//10
        if s==orig:
            return True
        return False
            
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-digit-is-pallindrome-or-not2751/1)