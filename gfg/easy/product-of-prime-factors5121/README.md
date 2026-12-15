# Product of Prime Factors

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a number  **n**  find the product of all unique prime factors of that number.

 **Examples:** 

```
Input: n = 5
Output: 5
Explanation: 5 has 1 prime factor i.e 5 only.

```

```
Input: n = 24
Output: 6
Explanation: 24 has 2 prime factors 3 and 2 where 3*2 = 6
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-15T11:22:02.353Z  

```py
class Solution:
    def primeProduct(self, n):
        result = 1

        # Check for factor 2
        if n % 2 == 0:
            result *= 2
            while n % 2 == 0:
                n //= 2

        # Check for odd prime factors up to sqrt(n)
        i = 3
        while i * i <= n:
            if n % i == 0:
                result *= i
                while n % i == 0:
                    n //= i
            i += 2

        # If n is still greater than 1, the remaining n is a prime factor
        if n > 1:
            result *= n

        return result
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/product-of-prime-factors5121/1)