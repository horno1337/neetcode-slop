class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        asd = set(nums)
        asd = sorted(asd)

        return asd == list(range(min(nums), max(nums) + 1)) and len(asd) == len(nums)