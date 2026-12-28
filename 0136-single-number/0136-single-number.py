class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        s = set()
        for x in nums:
            if x in s:
                s.remove(x)
            else:
                s.add(x)
        return s.pop()