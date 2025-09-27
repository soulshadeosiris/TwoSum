class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        hashMap = {}
        for i, num in enumerate(nums):
            needed = target - num
            if needed in hashMap:
                return [hashMap[needed], i]
            hashMap[num] = i
        return []