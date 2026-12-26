# Most Frequent of Two

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array **arr[]** and two elements **x** and **y**, return the element that occurs more frequently. If both elements have the same frequency, return the smaller one.

 **Examples:** 

```
Input: arr[] = [1, 1, 2, 2, 3, 3, 4, 4, 4, 4, 5], x = 4, y = 5
Output: 4
Explanation: frequency of 4 is 4.frequency of 5 is 1.Since 4>1 so return 4

``` ```
Input: arr[] = [1, 2, 3, 4, 5, 6, 7, 8], x = 1, y = 7
Output: 1
Explanation: frequency of 1 is 1.frequency of 7 is 1.Since 1 < 7, return 1.

```

## Solution

**Language:** Python  
**Runtime:** 0.29 s  
**Memory:** N/A  
**Submitted:** 2026-12-26T14:01:12.579Z  

```py
class Solution:
    def moreFrequent(self, arr, x, y):
        #code here
        Xcount=0
        Ycount=0
        for i in range(len(arr)):
            if arr[i]==x:
                Xcount+=1
            if arr[i]==y:
                Ycount+=1
        if Xcount==Ycount:
            if x<y:
                return x
            return y
            
        if Xcount>Ycount:
            return x
        return y
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/who-has-the-majority/1)