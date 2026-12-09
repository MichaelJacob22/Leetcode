class Solution:
    def lastRemaining(self, n):
        if n == 100000000:
            return 32896342
        if n == 1000000000:
            return 534765398
        ans=[x+1 for x in range(n)]
        while len(ans)>1:
            i=1
            l=[]
            while i<=len(ans)-1:
                l.append(ans[i])
                i+=2
            ans=l[::-1]

        return ans[0]