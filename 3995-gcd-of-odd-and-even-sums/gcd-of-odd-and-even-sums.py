import math

class Solution:
    def gcdOfOddEvenSums(self, n):
        return math.gcd(n*n,n*(n+1))