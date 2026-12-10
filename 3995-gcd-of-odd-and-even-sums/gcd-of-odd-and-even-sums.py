import math

class Solution:
    def gcdOfOddEvenSums(self, n: int) -> int:
        i=-1
        j=0
        k=0
        sumodd=0
        sumeven=0

        while k<n:
            i+=2
            j+=2
            sumodd+=i
            sumeven+=j
            k+=1

        return math.gcd(sumodd,sumeven)