# Reverse Sum Palindrome

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number, check if it can become a palindrome by repeated reverse and add operation 0 to 5 times.  

- Return **-1** if the number of iterations becomes more than **5**.
- Return that palindrome number if it becomes a palindrome else, it returns -1.

 **Examples:** 

```
Input: n = 23
Output: 55 
Explanation: reverse(23) = 32, then add 32 + 23 = 55 which is a palindrome. 

``` ```
Input: n = 73
Output: 121
Explanation: reverse(73) = 37, then 37 + 73 = 110 which is not a palindrome, again reverse(110) = 011, then 110 + 11 = 121 which is a palindrome.
```

 

```
Input: n = 11
Output: 11
Explanation: The number itself is palindrome.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-25T12:41:11.024Z  

```py
class Solution:
    def isSumPalindrome (self, n):
        # code here 
        for i in range(6):
            s=str(n)
            rev=s[::-1]
            if s==rev:
                return n
            n=n+int(rev)
        return -1
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-palindrome3857/1)