# Even Odd Positions

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array of car numbers **car[]**, an array of penalties **fine[]**, and an integer **date**, find the total fine collected on that date. The fine is collected based on parity, i.e., on an even date, fines are collected from odd-numbered cars, and on an odd date, fines are collected from even-numbered cars.

 **Examples:** 

```
Input: date = 12, car[] = [2375, 7682, 2325, 2352], fine[] = [250, 500, 350, 200]
Output: 600
Explanation: The date is 12 (even), so we collect the fine from odd-numbered cars. The odd-numbered cars and the fines associated with them are as follows:
2375 -> 250
2325 -> 350
The sum of the fines is 250+350 = 600
``` ```
Input: date = 8, car[] = [2222, 2223, 2224], fine[] = [200, 300, 400]
Output: 300
```

## Solution

**Language:** Python  
**Runtime:** 0.23 s  
**Memory:** N/A  
**Submitted:** 2026-12-27T13:41:46.548Z  

```py
class Solution:
    def totalFine(self, date, car, fine):
        total = 0
        # On an even date, target odd cars (rem == 1)
        # On an odd date, target even cars (rem == 0)
        target_parity = 1 if date % 2 == 0 else 0

        for c, f in zip(car, fine):
            if c % 2 == target_parity:
                total += f

        return total
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/find-the-fine4353/1)