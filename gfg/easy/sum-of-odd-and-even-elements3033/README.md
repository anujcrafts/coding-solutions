# Sum of Odd and Even

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an integer **n**, Return an array containing the sum of **odd** numbers and **even** numbers from 1 to n, where the first number is the sum of odd numbers and the second number is the sum of even numbers.

 **Examples:** 

```
Input: n = 5
Output: 9 6
Explanation: Odd numbers upto 5 are 1, 3, 5 and their sum = 1 + 3 + 5 = 9.Even numbers upto 5 are 2 and 4 and their sum = 2 + 4 = 6.

``` ```
Input: n = 6
Output: 9 12
Explanation: Odd numbers upto 6 are 1, 3, 5 and their sum = 1 + 3 + 5 = 9.Even numbers upto 5 are 2, 4 and 6 and their sum = 2 + 4 + 6 = 12.

```

## Solution

**Language:** Python  
**Runtime:** 0.11 s  
**Memory:** N/A  
**Submitted:** 2026-12-22T04:01:43.990Z  

```py
class Solution:
    def findSum(self, n):
        even_count = n // 2
        odd_count = (n + 1) // 2

        even = even_count * (even_count + 1)
        odd = odd_count * odd_count

        return [odd, even]
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/sum-of-odd-and-even-elements3033/1)