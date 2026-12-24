class Solution:
    def checkDivisibleBy36(self, s):
        # code here
      
        if int(s[-2:])%4==0 and sum(map(int,s))%9==0:
            return True
        return False