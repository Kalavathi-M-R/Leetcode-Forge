class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        cp=0
        for x in nums:
            if cp<2 or x!=nums[cp-2]:
                nums[cp]=x
                cp+=1
        return cp
