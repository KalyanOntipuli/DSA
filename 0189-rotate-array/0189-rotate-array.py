class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        """
        Do not return anything, modify nums in-place instead.
        1 2 3 4 5 6 7
        7           1 2 3 4 5 6
        6 7         1 2 3 4 5
        5 6 7       1 2 3 4
        4 5 6 7     1 2 3
        3 4 5 6 7   1 2
        2 3 4 5 6 7  1
        1 2 3 4 5 6 7 
        """
        l = len(nums)
        k = k%l
        nums[:] =  nums[l-k:] + nums[:l-k]
        