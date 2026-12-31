class Solution:
    def calculateMedian(self, nums: List[int]) -> float:
        n = len(nums)
        mid = n // 2

        if n % 2:
            return float(nums[mid])
        
        return (nums[mid - 1] + nums[mid]) / 2


    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if not nums1:
            return self.calculateMedian(nums2)
        
        if not nums2:
            return self.calculateMedian(nums1)
        
        return self.calculateMedian(sorted(nums1 + nums2))