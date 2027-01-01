class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        if len(nums) < 1:
            return 0
        for i in range(len(nums)-1, -1, -1):
            if nums[i] == val:
                nums.pop(i)
                nums.append("_")
        for i in range(len(nums)):
            if nums[i] == "_":
                return i
        return len(nums)

