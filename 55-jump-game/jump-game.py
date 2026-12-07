class Solution:
    def canJump(self, nums: list[int]) -> bool:
        
        ans=0
        for i in range(len(nums)):
            if ans<i:
                return False
            
            ans=max(ans,i+nums[i])
        
        return True