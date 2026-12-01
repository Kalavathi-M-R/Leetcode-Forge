class Solution:
    def sortColors(self, nums: list[int]) -> None:
        zeroes = nums.count(0)
        ones = nums.count(1)
        for i in range(len(nums)):
            if i<zeroes:
                nums[i]=0
            elif i<zeroes+ones:
                nums[i]=1
            else:
                nums[i]=2