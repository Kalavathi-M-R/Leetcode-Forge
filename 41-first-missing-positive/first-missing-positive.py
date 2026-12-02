class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        seen = set(nums)
        n = 1
        while n in seen:
            n+=1
        return n