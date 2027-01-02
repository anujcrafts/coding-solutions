# Remove Duplicates Sorted Array

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a sorted array **arr[]** containing positive integers, remove all duplicate elements from this array such that each element appears only once. Return an array containing these distinct elements in the same order as they appeared in the original array. **Examples :** 

```
Input: arr[] = [2, 2, 2, 2, 2]
Output: [2]
Explanation: After removing all the duplicates only one instance of 2 will remain i.e. [2] so modified array will contains 2 at first position and you should return array containing [2] after modifying the array.

``` ```
Input: arr[] = [1, 2, 4]
Output: [1, 2, 4]
Explanation: As the array does not contain any duplicates so you should return [1, 2, 4].
```

## Solution

**Language:** Python  
**Runtime:** 0.26 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T04:48:40.514Z  

```py
class Solution:
    def removeDuplicates(self, arr: list[int]) -> list[int]:
        if not arr:
            return []

        ans = [arr[0]]
        for i in range(1, len(arr)):
            if arr[i] != arr[i - 1]:
                ans.append(arr[i])

        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/remove-duplicate-elements-from-sorted-array/1)