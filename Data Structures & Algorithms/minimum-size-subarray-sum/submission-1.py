class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minsublen = float('inf')
        L = 0
        current_sum = 0

        for R in range(len(nums)):
            current_sum += nums[R]
            while current_sum >= target:
                minsublen = min(minsublen, R - L + 1)
                current_sum -= nums[L]
                L += 1

        return minsublen if minsublen != float('inf') else 0