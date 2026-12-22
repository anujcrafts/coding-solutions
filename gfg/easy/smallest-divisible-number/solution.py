import math


class Solution:

  def getSmallestDivNum(self, n):
    result = 1
    for i in range(1, n + 1):
      result = (result * i) // math.gcd(result, i)
    return result