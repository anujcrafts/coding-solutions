# Kth Prime Factor

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given two numbers  **n** and  **k**, find the kth prime factor of n. Prime factors are considered with repetition and are taken in non-decreasing order. If k is  greater than the total number of prime factors, return -1. 

 **Examples:** 

```
Input: n = 225, k = 2
Output: 3
Explaination: The prime factorization of 225 is 3 × 3 × 5 × 5. The prime factors in non-decreasing order are [3, 3, 5, 5]. The 2nd prime factor is 3.
```

```
Input: n = 81, k = 5
Output: -1
Explaination: The prime factorization of 81 is 3 × 3 × 3 × 3. The prime factors in non-decreasing order are [3, 3, 3, 3]. There is no 5th prime factor, so return -1.
```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-15T11:49:32.174Z  

```py
class Solution:
    def kthPrimeFactor(self, n, k):
        pf = []

        # Extract all prime factors up to sqrt(n)
        for i in range(2, int(n**0.5) + 1):
            while n % i == 0:  # Use 'while' instead of 'if' to capture repeated factors
                pf.append(i)
                n //= i

        # If n is still greater than 1, it is a prime factor itself
        if n > 1:
            pf.append(n)

        # Check if k is within bounds (1-based indexing)
        if k <= len(pf):
            return pf[k - 1]
        return -1
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/kth-prime-factor-of-a-number0132/1)