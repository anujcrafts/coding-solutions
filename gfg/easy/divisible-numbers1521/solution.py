class Solution:
    def nextDivisible(self, x, y):
       return x+(y-(x%y))