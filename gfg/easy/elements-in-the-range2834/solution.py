class Solution:
    def checkElements(self, start, end, arr):
        arr_set = set(arr)
        return all(num in arr_set for num in range(start, end + 1))