class Solution:
    def concatenatedString(self, s1: str, s2: str) -> str:
        # code here
        common=set(s1)&set(s2)
        result=''.join(ch for ch in s1+s2 if ch not in common)
        return result if result else -1