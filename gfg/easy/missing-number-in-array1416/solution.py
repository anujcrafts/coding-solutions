class Solution:
    def missingNum(self, arr: list[int]) -> int:
        n = len(arr) + 1
        expected_sum = n * (n + 1) // 2
        return expected_sum - sum(arr)