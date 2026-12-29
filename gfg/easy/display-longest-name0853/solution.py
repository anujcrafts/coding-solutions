class Solution:
    def longest(self, arr):
        # code here
        ans=arr[0]
        for s in arr:
            if len(s)>len(ans):
                ans=s
        return ans