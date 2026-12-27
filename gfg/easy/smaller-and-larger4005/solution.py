class Solution:
    def getMoreAndLess(self, arr, target):
        # code here
        
        greater=0
        less=0
        for i in arr:
            if i>=target:
                greater+=1
            if i<=target:
                less+=1
        return [less,greater]