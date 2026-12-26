class Solution:
    def isPalindrome(self, arr):
        # code here
        if arr==arr[::-1]:
            return True
        return False
