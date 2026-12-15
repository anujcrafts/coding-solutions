class Solution:
    def primeProduct(self, n):
        result = 1

        # Check for factor 2
        if n % 2 == 0:
            result *= 2
            while n % 2 == 0:
                n //= 2

        # Check for odd prime factors up to sqrt(n)
        i = 3
        while i * i <= n:
            if n % i == 0:
                result *= i
                while n % i == 0:
                    n //= i
            i += 2

        # If n is still greater than 1, the remaining n is a prime factor
        if n > 1:
            result *= n

        return result