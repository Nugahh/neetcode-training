class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}

        for i, x in enumerate(nums):
            diff = target - x
            if x in seen:
                return [seen[x], i]
            seen[diff] = i