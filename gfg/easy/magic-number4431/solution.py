class Solution:
    def nthMagicNo(self, n: int) -> int:
        ans = 0
        power = 5

        while n > 0:
            if n & 1:
                ans += power
            power *= 5
            n >>= 1

        return ans