class Solution:
    def arrayChange(self, nums, operations):
        f={}
        for i in range(len(nums)):
            f[nums[i]]=i
        
        for i,j in operations:
            nums[f[i]]=j

            f[j] = f.pop(i)
            
        return nums