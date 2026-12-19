import math


class Solution:

  def getDivisors(self, n):
    small_divisors = []
    large_divisors = []

    for i in range(1, math.isqrt(n) + 1):
      if n % i == 0:
        small_divisors.append(i)
        if i != n // i:
          large_divisors.append(n // i)

    return small_divisors + large_divisors[::-1]