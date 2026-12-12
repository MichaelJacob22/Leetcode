class Solution:
    def winningPlayer(self, x, y):
        
        for _ in range(min(x,int(y/4))):
            Alice=0
            Bob=0

            if x>=1:
                Alice+=75
                x-=1
            
            if x>=1:
                Bob+=75
                x-=1
            
            if y>=4:
                Alice+=40
                y-=4

            if y>=4:
                Bob+=40
                y-=4


            if Alice != 115:
                return "Bob"
            
            elif Alice == Bob == 115:
                continue
            else:
                return "Alice"

        return "Bob"
    