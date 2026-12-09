class Solution:
    def lastRemaining(self, n: int) -> int:
        head = step = r = 1
        remain = n
        while remain > 1:
            if r or remain % 2:
                head += step
            remain //= 2
            step *= 2
            r = not r
        return head