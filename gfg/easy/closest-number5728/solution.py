class Solution:
    def closestNumber(self, n: int, m: int) -> int:
        # Truncate division toward zero so n1 is the multiple closer to zero
        q = int(n / m)

        # 1st possible closest number
        n1 = m * q

        # 2nd possible closest number (further from zero)
        if n * m > 0:
            n2 = m * (q + 1)
        else:
            n2 = m * (q - 1)

        # Return n1 only if it is strictly closer; on a tie, n2 has the larger |value|
        if abs(n - n1) < abs(n - n2):
            return n1
        return n2