# Remove Consonants

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s**, remove all consonants and return the modified string containing only vowels.

If the string does not contain any vowels, return an empty string.

 **Examples:** 

```
Input: s = "abEkipo"
Output: "aEio"
Explanation: a, E, i, o are only vowels in the string.

``` ```
Input: s = "rrty"
Output: ""
Explanation: There are no vowels.

```

 **Constraints** 1 ≤ n ≤ 105, n is length of the string The string should consist of only alphabets.

## Solution

**Language:** Python  
**Runtime:** 0.05 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T12:38:09.554Z  

```py
class Solution:
    def remConsonants(self, s):
        # code here
        ans=''
        for i in s:
            if i.lower() in 'aeiou':
                ans+=i
        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/c-program-to-remove-consonants-from-a-string1945/1)