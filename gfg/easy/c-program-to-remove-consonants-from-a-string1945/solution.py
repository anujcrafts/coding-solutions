class Solution:
    def remConsonants(self, s):
        # code here
        ans=''
        for i in s:
            if i.lower() in 'aeiou':
                ans+=i
        return ans