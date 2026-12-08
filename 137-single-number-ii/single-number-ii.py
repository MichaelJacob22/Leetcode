class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        f={}

        for i in nums:
            f[i]=f.get(i,0)+1
        
        return next((k for k, v in f.items() if v == 1), None)