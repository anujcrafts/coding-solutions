# Sum 1 to n Divisors

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a positive integer **n,** The task is to find the value of **Σi** **F(i)** where i is from 1 to n and function ***F(i)** * is defined as the sum of all divisors of **i**.

 **Examples:** 

```
Input: n = 4
Output: 15
Explanation:
F(1) = 1
F(2) = 1 + 2 = 3
F(3) = 1 + 3 = 4
F(4) = 1 + 2 + 4 = 7
F(1) + F(2) + F(3) + F(4) = 1 + 3 + 4 + 7 = 15

``` ```
Input: n = 5
Output: 21
Explanation:
F(1) = 1
F(2) = 1 + 2 = 3
F(3) = 1 + 3 = 4
F(4) = 1 + 2 + 4 = 7
F(5) = 1 + 5 = 6
F(1) + F(2) + F(3) + F(4) + F(5) = 1 + 3 + 4 + 7 + 6 = 21
``` ```
Input: n = 1
Output: 1
Explanation: F(1) = 1
```

## Solution

**Language:** Python  
**Runtime:** 0.07 s  
**Memory:** N/A  
**Submitted:** 2026-12-19T10:57:01.956Z  

```py
class Solution:
    def sumOfDivisors(self, n):
    	#code here
    	total=0
    	for i in range(1,n+1):
    	    total+=i*(n//i)
    	return total
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-all-divisors-from-1-to-n4738/1)