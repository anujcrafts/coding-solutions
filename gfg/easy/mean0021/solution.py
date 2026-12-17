class Solution:
    def findMean(self, arr):
        # code here 
        sum=0
        n=len(arr)
        for i in range(n):
            sum+=arr[i]
            avg=sum//n
        return avg