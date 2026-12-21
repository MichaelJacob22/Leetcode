class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans=0

        for i in range(len(nums)):

            ma=mi=nums[i]
            for j in range(i,len(nums)):
                ma=max(ma,nums[j])
                mi=min(mi,nums[j])
                ans+=ma-mi

        return ans
