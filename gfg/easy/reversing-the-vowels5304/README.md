# Reverse Vowels

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s** consisting of lowercase English alphabets, reverse only the vowels present in it and return the resulting string.

 **Examples:** 

```
Input: s = "geeksforgeeks"
Output: "geeksforgeeks"
Explanation: The vowels are: 'e', 'e', 'o', 'e', 'e'. Reverse of these is also 'e', 'e', 'o', 'e', 'e'.

``` ```
Input: s = "practice"
Output: "prectica"
Explanation: The vowels are 'a', 'i', 'e'. Reverse of these is 'e', 'i', 'a'.

``` ```
Input: s = "bcdfg"
Output: "bcdfg"
Explanation: There are no vowels in s.
```

## Solution

**Language:** Python  
**Runtime:** 0.15 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T07:43:56.653Z  

```py
class Solution:

    def modify(self, s: str) -> str:
        ''' code here '''
        vowels=set('aeiou')
        chars=list(s)
        left,right=0,len(chars)-1
        while left<right:
            while left<right and chars[left] not in vowels:
                left+=1
            while left<right and chars[right] not in vowels:
                right-=1
            chars[left], chars[right]=chars[right], chars[left]
            left+=1
            right-=1
        return "".join(chars)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/reversing-the-vowels5304/1)