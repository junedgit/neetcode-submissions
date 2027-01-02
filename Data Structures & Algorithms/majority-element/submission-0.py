class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        ref = nums[0]
        ref_max = 0
        for x in nums:
            if ref_max > (len(nums)//2):
                return ref
            if x == ref:
                ref_max += 1
            elif x != ref and ref_max == 0:
                ref = x
                ref_max = 1
            else:
                ref_max -= 1
        return ref
            
