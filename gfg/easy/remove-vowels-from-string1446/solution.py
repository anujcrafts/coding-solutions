class Solution:
    def removeVowels(self, s):
        # code here
        vowel="aeiou"
        for ch in vowel:
            s=s.replace(ch,"")
        return s