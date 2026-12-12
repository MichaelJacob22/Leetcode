class Solution:
    def winningPlayer(self, x, y):
       return "Bob" if min(x,y//4)%2 == 0 else "Alice"