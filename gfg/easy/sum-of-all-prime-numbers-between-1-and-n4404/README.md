# Sum of Primes in Set from 1 to n

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive integer  **n**, compute and return the sum of all prime numbers between  **1**  and  **n**  (inclusive).

 **Examples:** 

```
Input: n = 5
Output: 10
Explanation: 2, 3 and 5 are prime numbers between 1 and 5(inclusive), and their sum is 2 + 3 + 5 = 10.

```

```
Input: n = 10
Output: 17
Explanation: 2, 3, 5 and 7 are prime numbers between 1 and 10(inclusive), and their sum is 2 + 3 + 5 + 7 = 17.

```

## Solution

**Language:** Python  
**Runtime:** N/A  
**Memory:** N/A  
**Submitted:** 2026-12-15T12:13:41.717Z  

```py
class Solution:
    def primeSum(self, n):
        prime = []
        result = 0

        for num in range(2, n + 1):
            is_prime = True
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    is_prime = False
                    break
            if is_prime:
                prime.append(num)

        for j in range(len(prime)):
            result += prime[j]

        return result
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-all-prime-numbers-between-1-and-n4404/1)