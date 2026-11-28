class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}

        for i, num in enumerate(nums):
            x = target - num

            if x in seen:
                return [seen[x], i]
            
            seen[num] = i
        return []