class Solution:
    def convertToBase7(self, num: int) -> str:
        if num == 0:
            return "0"
        a=""
        if abs(num)!=num:
            b=-1
        else:
            b=1
        num=abs(num)
        while num>0:
            a+=str(num%7)
            num=num//7
        a=list(a)
        a=a[::-1]
        a="".join(a)
        a=str(int(a)*b)
        return a