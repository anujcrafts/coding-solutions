class Solution:
    def binarySubstring(self, s: str) -> int:
        # code here
        one=s.count('1')
        return one*(one+1)//2