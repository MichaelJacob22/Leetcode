class Solution:
    def findOriginalArray(self, changed: list[int]) -> list[int]:
        if len(changed)%2!=0:
            return []
        
        changed.sort()
        original=[]
        count={}

        for i in changed:
            count[i]=count.get(i,0)+1
        
        for x in changed:
            if count[x] == 0:
                continue
            
            if count.get(x*2,0) == 0:
                return []
            
            original.append(x)
            count[x]-=1
            count[2*x]-=1
        
        return original