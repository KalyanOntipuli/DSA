class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        sum = 0 
        length = len(nums)
        for x in nums:
            sum+=x
        return len(nums)*(len(nums)+1)//2 - sum
        