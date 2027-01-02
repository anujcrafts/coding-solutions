# Reverse String with Spaces Intact

![Difficulty](https://img.shields.io/badge/Difficulty-Easy-green)

## Problem

Given a string **s**, reverse the string without altering the positions of the **spaces**.

 **Examples :** 

```
Input: s = "Help others"
Output: "sreh topleH"
Explanation: The space remains at the same position (index 4), while all the non-space characters are reversed.
``` ```
Input: s = "geeksforgeeks"
Output: "skeegrofskeeg"
Explanation: Since there are no spaces in the string, the entire string is reversed.
```

## Solution

**Language:** Python  
**Runtime:** 0.09 s  
**Memory:** N/A  
**Submitted:** 2027-01-02T04:39:51.437Z  

```py
class Solution:
    def reverses(self, s):
        # code here
        char=list(s)
        l=0
        r=len(s)-1
        while l<r:
            if char[l]==" ":
                l+=1
            elif char[r]==" ":
                r-=1
            else:
                char[l],char[r]=char[r],char[l]
                l+=1
                r-=1
        return "".join(char)
```

---

[View on GeeksforGeeks](https://practice.geeksforgeeks.org/problems/reverse-a-string-with-spaces-intact5213/1)