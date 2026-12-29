class Solution:

    def firstAlphabet(self, s: str) -> str:
        ''' code here '''
        return "".join(word[0] for word in s.split())