import math


class Solution:

  def quadraticRoots(self, a, b, c):
    d = (b * b) - (4 * a * c)

    if d < 0:
      return [-1]

    sqrt_d = math.sqrt(d)
    x1 = math.floor((-b + sqrt_d) / (2 * a))
    x2 = math.floor((-b - sqrt_d) / (2 * a))

    return [max(x1, x2), min(x1, x2)]