class Solution:
    def wiggleSort(self, nums: list[int]) -> None:
      s = sorted(nums)
      half = (len(nums)+1)//2
      small = s[:half] [::-1]
      big = s[half:] [::-1]
      nums[::2] =small
      nums[1::2]=big
        