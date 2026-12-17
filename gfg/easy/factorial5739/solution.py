class Solution:
    def factorial(self, n: int) -> int:
        fact=1
        # code here
        for i in range(1,n+1):
            fact*=i
        return fact