class Solution:
    def firstSearch(self, arr: list[int], k: int) -> int:
        # Code Here
        low=0
        high=len(arr)-1
        ans=-1
        while high>=low:
            mid=(low+high)//2
            if arr[mid]==k:
                ans=mid
                high=mid-1
            elif arr[mid]<k:
                low=mid+1
            else:
                high=mid-1
        return ans