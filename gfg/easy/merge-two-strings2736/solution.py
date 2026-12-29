class Solution:
    def merge(self, s1: str, s2: str) -> str:
        # code here
        ans=""
        for i in range(max(len(s1),len(s2))):
            if i<len(s1):
                ans+=s1[i]
            if i<len(s2):
                ans+=s2[i]
        return ans