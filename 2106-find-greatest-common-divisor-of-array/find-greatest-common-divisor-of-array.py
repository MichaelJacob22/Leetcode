import math
class Solution:
    def findGCD(self, nums):
        return math.gcd(min(nums),max(nums))