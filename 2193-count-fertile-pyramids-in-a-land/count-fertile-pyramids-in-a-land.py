class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        def count(dp):
            dp=[row[:] for row in dp]
            ans=0
            for i in range(len(grid)-2, -1, -1):
                for j in range(1,len(grid[0])-1):
                    if dp[i][j]==1:
                        dp[i][j]=min(dp[i+1][j-1],dp[i+1][j+1],dp[i+1][j])+1
                        ans+=dp[i][j]-1
            return ans
        return count(grid) + count(grid[::-1])