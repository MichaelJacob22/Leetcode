import math

class Solution:
    def findGCD(self, nums):
        a=min(nums)
        b=max(nums)

        return math.gcd(a,b)