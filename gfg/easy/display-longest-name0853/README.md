# Longest Word

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given an array arr[] containing strings of names. Your task is to return the longest string. If there are multiple names of the longest size, return the **first** occurring name.

 **Examples :** 

```
Input: arr[] = ["Geek", "Geeks", "Geeksfor", "GeeksforGeek", "GeeksforGeeks"]
Output: "GeeksforGeeks"
Explanation: Name "GeeksforGeeks" has maximum length among all names. 

``` ```
Input: arr[] = ["Apple", "Mango", "Orange", "Banana"]
Output: "Orange"
Explanation: Names "Orange" and "Banana" both have maximum length among all names but Orange comes first so answer will be "Orange". 
```

## Solution

**Language:** Python  
**Runtime:** 0.03 s  
**Memory:** N/A  
**Submitted:** 2026-12-29T03:42:35.208Z  

```py
class Solution:
    def longest(self, arr):
        # code here
        ans=arr[0]
        for s in arr:
            if len(s)>len(ans):
                ans=s
        return ans
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/display-longest-name0853/1)