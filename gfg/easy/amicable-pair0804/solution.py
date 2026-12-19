import math

class Solution:
    def isAmicable(self, a, b):
        def sum_proper_divisors(n):
            if n <= 1:
                return 0
            total = 1
            for i in range(2, math.isqrt(n) + 1):
                if n % i == 0:
                    total += i
                    if i != n // i:
                        total += n // i
            return total

        return sum_proper_divisors(a) == b and sum_proper_divisors(b) == a