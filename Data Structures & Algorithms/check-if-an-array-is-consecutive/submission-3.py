class Solution:
    def isConsecutive(self, nums: List[int]) -> bool:
        asd = set(nums)
        nums= sorted(nums)
        asd = sorted(asd)

        if len(nums)==len(asd):
            return asd == list(range(min(nums), max(nums) + 1))
        return False