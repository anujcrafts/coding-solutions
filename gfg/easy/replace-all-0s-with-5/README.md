# Replace all 0's with 5

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

You are given an integer **n**. You need to convert all zeroes of **n** to 5.

 **Examples:** 

```
Input: n = 1004
Output: 1554
Explanation: There are two zeroes in 1004 on replacing all zeroes with 5, the new number will be 1554.

``` ```
Input: n = 121
Output: 121
Explanation: Since there are no zeroes in 121, the number remains as 121.
```

## Solution

**Language:** Python  
**Runtime:** 0.02 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T13:07:42.668Z  

```py
class Solution:
    def convertFive(self, n):
        if n == 0:
            return 5

        result = 0
        place = 1

        while n > 0:
            digit = n % 10
            if digit == 0:
                digit = 5
            result += digit * place
            place *= 10
            n //= 10

        return result
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/replace-all-0s-with-5/1)