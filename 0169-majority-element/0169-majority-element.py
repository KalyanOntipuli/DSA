class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        count=0
        max_ele=nums[0]
        d = dict()
        for num in nums:
            if num in d:
                d[num] += 1
                if d[num] > count:
                    count+=1
                    max_ele = num
            else:
                d[num]=1
        return max_ele
        
        