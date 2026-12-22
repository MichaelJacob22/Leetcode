class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f={}
        for i in s:
            f[i]=f.get(i,0)+1
        ans = dict(sorted(f.items(),key = lambda x:x[1], reverse=True))
        
        c=0
        count=0
        for i in ans.values():
            if c==k:
                break
            
            count+=i
            c+=1

        return len(s)-count