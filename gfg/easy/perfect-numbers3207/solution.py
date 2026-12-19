import math

class Solution:
    def isPerfect(self, n):
        if n <= 1:
            return False

        total = 1  # 1 is a proper factor for all n > 1

        for i in range(2, int(math.isqrt(n)) + 1):
            if n % i == 0:
                total += i
                if i != n // i:
                    total += n // i

        return total == n