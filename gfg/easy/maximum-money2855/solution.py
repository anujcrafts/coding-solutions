class Solution:
    def maximizeMoney(self, n: int, k: int) -> int:
        profit=0
        i=1# code here
        while i<=n:
            profit+=k
            i+=2
        return profit
            