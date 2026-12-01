class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return 1
        nums.sort()
        
        
        le = 0
        longest = 0

        for i in range(1,len(nums)):
            
            start = nums[i]

            if start - 1 == nums[i-1]:
                le +=1
                longest = max(le, longest)
            
            elif start == nums[i-1]:
                continue
            
            else:

                le = 0

        return longest + 1

            



        

        