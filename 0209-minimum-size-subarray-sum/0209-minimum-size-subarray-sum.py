class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        l=0
        sum=0
        min_length = float('inf')
        for r in range(0,len(nums)):
            sum=sum+nums[r]
            while(sum>=target):
                min_length = min(min_length,r-l+1)
                sum=sum-nums[l]
                l+=1
        if min_length == float('inf'):
            return 0
        return min_length




        