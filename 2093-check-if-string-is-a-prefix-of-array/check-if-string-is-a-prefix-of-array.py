class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        a=""
        for i in words:
            a+=i
            if a == s:
                return True 
        return False