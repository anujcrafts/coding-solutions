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