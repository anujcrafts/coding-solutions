class Solution:
    def moreFrequent(self, arr, x, y):
        #code here
        Xcount=0
        Ycount=0
        for i in range(len(arr)):
            if arr[i]==x:
                Xcount+=1
            if arr[i]==y:
                Ycount+=1
        if Xcount==Ycount:
            if x<y:
                return x
            return y
            
        if Xcount>Ycount:
            return x
        return y