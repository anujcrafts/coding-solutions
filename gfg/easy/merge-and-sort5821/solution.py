class Solution:
    def mergeNsort(self, arr1, arr2):
        # code here
        return sorted(set(arr1+arr2))