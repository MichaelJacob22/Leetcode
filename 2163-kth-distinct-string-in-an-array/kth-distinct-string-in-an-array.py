class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        f={}

        for i in arr:
            f[i]=f.get(i,0)+1
        
        count=0
        for i in arr:
            if f[i]==1:
                count+=1
                if count == k:
                    return i
        return ""