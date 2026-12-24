# Final Value of Number

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

A person randomly chooses a number between 1 and 10 and performs the following operations:

- Double the chosen number.
- Add an even number  (given as input) to the result obtained in Step 1.
- Divide the result from Step 2 by 2.
- Subtract the original chosen number n from the result obtained in Step 3.

Your task is to find the final value obtained after performing all the above operations.

 **Examples:** 

```
Input: k = 10
Output: 5
Explanation:
Suppose chosen number is 3, then after
Step 1: number = 6
Step 2: number = 6 + 10 = 16
Step 3: number = 16/2 = 8
Step 4: 8-3 = 5(required answer).
``` ```
Input: k = 2
Output: 1
Explanation:
Suppose chosen number is 8, then after
Step 1: number = 16
Step 2: number = 16+2 = 18
Step 3: number = 18/2 = 9
Step 4: 9-8 = 1(required answer).
```

## Solution

**Language:** Python  
**Runtime:** 0.12 s  
**Memory:** N/A  
**Submitted:** 2026-12-24T14:43:29.898Z  

```py
import random 
class Solution:
    def mindGame(self, k):
        # code here
        a=random.randint(1,10)
        return ((2*a+k)//2)-a
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/mind-game3637/1)