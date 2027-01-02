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