class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        final = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]: # handles first num duplicate
                continue
            for j in range(i + 1, len(nums)):
                if j > i + 1 and nums[j] == nums[j - 1]: # handles second
                    continue
                L = j + 1
                R = len(nums) - 1
                while L < R:
                    if nums[i] + nums[j] + nums[L] + nums[R] == target:
                        if L > j + 1 and nums[L] == nums[L - 1]: # third duplicate
                            L += 1
                            continue
                        final.append([nums[i], nums[j], nums[L], nums[R]])
                        L += 1
                        R -= 1
                    elif nums[i] + nums[j] + nums[L] + nums[R] < target:
                        L += 1
                    elif nums[i] + nums[j] + nums[L] + nums[R] > target:
                        R -= 1
        return final