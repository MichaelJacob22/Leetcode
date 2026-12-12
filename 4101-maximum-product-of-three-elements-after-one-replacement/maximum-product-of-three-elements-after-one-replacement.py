class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        l=[]
        ans=10**5

        for i in nums:
            l.append(abs(i))

        for _ in range(2):
            ans*=max(l)
            l.remove(max(l))
        
        return ans