class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        final = []
        hashtable = {}
        magic_number = len(nums) / 3
        for num in nums:
            if num in hashtable:
                hashtable[num] += 1
            else:
                hashtable[num] = 1
        for (key, value) in hashtable.items():
            if value > magic_number:
                final.append(key)
        return final