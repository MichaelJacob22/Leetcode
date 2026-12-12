class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        l=[]
        ans=10**5

        for i in nums:
            l.append(abs(i))

        l.sort(reverse=True)
        
        return ans*l[0]*l[1]