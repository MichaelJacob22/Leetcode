class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        a=""
        b = "-" if num<0 else ""
        num=abs(num)
        while num>0:
            a+=str(num%7)
            num=num//7
        a=list(a)
        return b + "".join(a[::-1])