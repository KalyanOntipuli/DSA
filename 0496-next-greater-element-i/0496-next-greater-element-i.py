class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n = len(nums2)
        output = [-1] *n
        stack = []
        for i in range(n-1,-1,-1):
            while(stack and stack[-1]<=nums2[i]):
                stack.pop()
            if stack:
                output[i] = stack[-1]
            stack.append(nums2[i])
        
        result=[]
        for x in nums1:
            result.append(output[nums2.index(x)])
        return result