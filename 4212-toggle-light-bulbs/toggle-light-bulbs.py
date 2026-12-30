from collections import Counter

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        f=Counter(bulbs)
        ans=[]

        for k,v in f.items():
            if v%2 !=0:
                ans.append(k)
        
        ans.sort()
        return ans