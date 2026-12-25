class Solution:
    def cubeRoot(self, n: int) -> int:
        # code here
        ans=int(n**(1/3))
        if (ans+1)**3<=n:
            return ans+1
        return ans