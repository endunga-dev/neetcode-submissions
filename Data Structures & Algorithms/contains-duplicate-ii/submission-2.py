class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        mappy = {}
        for i in range(len(nums)): # Make dict of nums that map to indexes
            if not nums[i] in mappy: # if that number isnt in the dictionary keys
                mappy[nums[i]] = i # Add it and map it to its index
            else:
                difference = abs(i - mappy[nums[i]])
                if difference <= k:
                    return True
                mappy[nums[i]] = i # reassign latest index to current num if it was in mappy and wasnt the difference
        return False
            