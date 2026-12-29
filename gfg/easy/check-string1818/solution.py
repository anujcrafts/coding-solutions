class Solution:
    def allCharactersSame (self, s):
        # code here
        if len(set(s))==1:
            return True
        return False