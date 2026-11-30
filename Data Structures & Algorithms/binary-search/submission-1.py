class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums) - 1
        midpoint = (low + high) // 2
        while low <= high:
            if nums[midpoint] == target:
                return midpoint
            elif nums[midpoint] < target:
                low = midpoint + 1
                midpoint = (low + high) // 2
            elif nums[midpoint] > target:
                high = midpoint - 1
                midpoint = (low + high) // 2
        return -1