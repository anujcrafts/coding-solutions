class Solution:
    def kthPrimeFactor(self, n, k):
        pf = []

        # Extract all prime factors up to sqrt(n)
        for i in range(2, int(n**0.5) + 1):
            while n % i == 0:  # Use 'while' instead of 'if' to capture repeated factors
                pf.append(i)
                n //= i

        # If n is still greater than 1, it is a prime factor itself
        if n > 1:
            pf.append(n)

        # Check if k is within bounds (1-based indexing)
        if k <= len(pf):
            return pf[k - 1]
        return -1