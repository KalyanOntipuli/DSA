class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        output= []
        for x in nums1:
            index = nums2.index(x)
            for i in range(index+1,len(nums2),1):
                if nums2[i]>x:
                    output.append(nums2[i])
                    break
            else:    
                output.append(-1)
        return output
        