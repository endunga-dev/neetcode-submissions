class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(nums)):
            j = i + 1
            while j < len(nums):
                if nums[i] < nums[j]:
                    j += 1
                    continue
                elif nums[i] > nums[j]:
                    temp = nums[i]
                    nums[i] = nums[j]
                    nums[j] = temp
                    j += 1
                elif nums[i] == nums[j]:
                    j += 1
                    continue
        return nums
                