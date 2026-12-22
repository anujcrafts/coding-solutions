class Solution:
    def findSum(self, n):
        even_count = n // 2
        odd_count = (n + 1) // 2

        even = even_count * (even_count + 1)
        odd = odd_count * odd_count

        return [odd, even]