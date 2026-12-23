class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        if len(nums) == 1:
            return nums[0]

        i = 1
        while i< len(nums) and nums[i] > nums[i-1]:
            i += 1
        
        if i == len(nums):
            return nums[0]
        else:
            return nums[i]
        
        