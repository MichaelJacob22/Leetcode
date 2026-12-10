class Solution:
    def jump(self, nums: list[int]) -> int:
        a=0
        b=0
        c=0

        for i in range(len(nums)-1):
            c=max(c,nums[i]+i)

            if i==b:
                a+=1
                b=c
        return a