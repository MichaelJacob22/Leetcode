class Solution:
    def secondHighest(self, s: str) -> int:
        a=[]
        for i in s:
            if i.isdigit() and int(i) not in a:
                a.append(int(i))
        a.sort()
        return a[-2] if len(a)>1 else -1