# Alternative Sorting

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr** of distinct integers. Rearrange the array in such a way that the first element is the largest and the second element is the smallest, the third element is the second largest and the fourth element is the second smallest, and so on.

 **Examples:** 

```
Input: arr[] = [7, 1, 2, 3, 4, 5, 6]
Output: [7, 1, 6, 2, 5, 3, 4]
Explanation: The first element is first maximum and second element is first minimum and so on.

``` ```
Input: arr[] = [1, 6, 9, 4, 3, 7, 8, 2]
Output: [9, 1, 8, 2, 7, 3, 6, 4]
Explanation: The first element is first maximum and second element is first minimum and so on.
```

## Solution

**Language:** Python  
**Runtime:** 0.06 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T14:14:30.205Z  

```py
class Solution:
    def alternateSort(self, arr):
        # code here
        arr.sort()
        l=0
        r=len(arr)-1
        res=[]
        while l<=r:
            if l!=r:
                res.append(arr[r])
                res.append(arr[l])
            else:
                res.append(arr[l])
            l+=1
            r-=1
        return res
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/alternative-sorting1311/1)