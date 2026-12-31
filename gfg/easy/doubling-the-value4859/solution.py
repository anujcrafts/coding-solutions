class Solution:
    def solve(self, b: int, arr: list[int]) -> int:
        # code here
        for i in range(len(arr)):
            if arr[i]==b:
                b=2*b
        return b