class Solution(object):
    def smallestNumber(self, n, t):
        """
        :type n: int
        :type t: int
        :rtype: int
        """
        while True:
            b = 1
            temp = n
            while temp > 0:
                b *= temp % 10
                temp //= 10
            if b % t == 0:
                return n
            n += 1