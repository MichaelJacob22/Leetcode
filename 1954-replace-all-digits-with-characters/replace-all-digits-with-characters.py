class Solution:
    def replaceDigits(self, s: str) -> str:
        ans=""

        for i in s:
            if i.isdigit():
                a=chr(ord(ans[-1])+int(i))
            else:
                a=i
            ans+=a
        return ans