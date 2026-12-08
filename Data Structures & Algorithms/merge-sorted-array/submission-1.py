class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        L, R = m, len(nums1) - 1
        while R >= m:
            for i in range(len(nums2)):
                nums1[R] = nums2[i]
                R -= 1
        nums1.sort()