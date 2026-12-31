# Common in 3 Sorted

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given three sorted arrays in non-decreasing order, return all common elements in non-decreasing order across these arrays.

- If there are no common, return an empty array.
- Include each common element only once in the output.

 **Examples :** 

```
Input: a[] = [1, 5, 10, 20, 40, 80], b[] = [6, 7, 20, 80, 100], c[] = [3, 4, 15, 20, 30, 70, 80, 120]
Output: [20, 80]
Explanation: The elements 20 and 80 appear in all three arrays a, b, and c, making them the only common elements, so the output is [20, 80].
``` ```
Input: a[] = [1, 2, 3, 4, 5], b[] = [6, 7], c[] = [8, 9, 10]
Output: []
Explanation: Since none of the elements in arrays a, b, and c appear in all three arrays, there are no common elements, so the output is [].
``` ```
Input: a[] = [1, 1, 1, 2, 2, 2], b[] = [1, 1, 2, 2, 2], c[] = [1, 1, 1, 1, 2, 2, 2, 2]
Output: [1, 2]
Explanation: Ignoring duplicates, 1 and 2 are present in all three arrays, so the output is [1, 2].
```

## Solution

**Language:** Python  
**Runtime:** 0.11 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T15:35:45.445Z  

```py
class Solution:
    def commonElements(self, a: list[int], b: list[int], c: list[int]) -> list[int]:
        # code here
        i=j=k=0
        res=[]
        while i<len(a) and j<len(b) and k<len(c):
            if a[i]==b[j]==c[k]:
                if not res or res[-1]!=a[i]:
                    res.append(a[i])
                i+=1
                j+=1
                k+=1
            elif a[i]<b[j]:
                i+=1
            elif b[j]<c[k]:
                j+=1
            else:
                k+=1
        return res
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/common-elements1132/1)