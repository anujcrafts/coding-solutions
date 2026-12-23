class Solution:
    def countDivisibles(self, a, b, m):
        return (b // m) - ((a - 1) // m)