
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [1] * n
        right = [1] * n

        for i in range(1, n):
            left[i] = 2
            if i > 1 and nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                left[i] = left[i-1] + 1

        for i in range(n-2, -1, -1):
            right[i] = 2
            if i < n-2 and nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                right[i] = right[i+1] + 1

        ans = max(left)

        for i in range(n):
            if i > 0:
                ans = max(ans, left[i-1] + 1)

            if i < n-1:
                ans = max(ans, right[i+1] + 1)

            if 0 < i < n-1:
                diff = nums[i+1] - nums[i-1]

                if diff % 2 == 0:
                    d = diff // 2
                    curr = 3

                    if i > 1 and nums[i-1] - nums[i-2] == d:
                        curr += left[i-1] - 1

                    if i < n-2 and nums[i+2] - nums[i+1] == d:
                        curr += right[i+1] - 1

                    ans = max(ans, curr)

        return min(ans, n)
