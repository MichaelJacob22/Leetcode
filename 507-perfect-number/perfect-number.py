class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num<=1:
            return False

        a=1

        for i in range(2,int(num**0.5)+1):
            
            if num%i==0:
                a+=i

                if i!=num//i:
                    a+=num//i

        return True if num == a else False
