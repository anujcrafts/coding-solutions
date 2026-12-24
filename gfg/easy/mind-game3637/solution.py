import random 
class Solution:
    def mindGame(self, k):
        # code here
        a=random.randint(1,10)
        return ((2*a+k)//2)-a