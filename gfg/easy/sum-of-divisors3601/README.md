# Sum of Divisors

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a natural number n, calculate sum of all its proper divisors. A proper divisor of a natural number is the divisor that is strictly less than the number. **Examples:** 

```
Input: n = 10
Output: 8 
Explanation: Proper divisors 1 + 2 + 5 = 8. 

``` ```
Input: n = 6
Output: 6
Explanation: Proper divisors 1 + 2 + 3 = 6. 

```

 **Constraints:** 2<= n <=106

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-23T13:35:12.952Z  

```py
import math as m
class Solution:
    def divSum (self, n):
        # code here 
        sum=1
        for i in range(2,m.isqrt(n)+1):
            if n%i==0:
                sum+=i
                if i*i!=n:
                    sum+=n//i
        return sum
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-divisors3601/1)