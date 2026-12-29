class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left_total=0
        for i in range(0,len(nums)-1):
            if left_total - sum(nums[i+1:])==0:
                return i
            left_total+=nums[i]
        if left_total == 0:
            return len(nums)-1
        return -1
        