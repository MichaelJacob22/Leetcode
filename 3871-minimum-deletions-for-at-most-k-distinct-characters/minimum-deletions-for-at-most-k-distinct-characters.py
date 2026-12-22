class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f={}
        for i in s:
            f[i]=f.get(i,0)+1
        
        return sum(sorted(f.values(),reverse=True)[k:])