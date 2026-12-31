# First 1 in Sorted Binary

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a sorted array **arr** consisting of **0** s and **1** s. The task is to find the index (0-based indexing) of the first **1** in the given array.

 **NOTE:** If one is not present then, return -1.

 **Examples :** 

```
Input : arr[] = [0, 0, 0, 0, 0, 0, 1, 1, 1, 1]
Output : 6
Explanation: The index of first 1 in the array is 6.

``` ```
Input : arr[] = [0, 0, 0, 0]
Output : -1
Explanation: 1's are not present in the array.
```

## Solution

**Language:** Python  
**Runtime:** 0.58 s  
**Memory:** N/A  
**Submitted:** 2026-12-31T12:32:42.921Z  

```py
class Solution:
    def firstIndex(self, arr):
        # code here
        low=0
        high=len(arr)-1
        ans=-1
        while low<=high:
            mid=(low+high)//2
            if arr[mid]==1:
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans

```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/index-of-first-1-in-a-sorted-array-of-0s-and-1s4048/1)