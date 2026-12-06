class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """

        nums_len = len(nums)

        if 1 > nums_len < 104:
            return

        count = 0

        for num in nums:
            if -231 > num > 231 - 1:
                return
            
            if num == 0:
                nums.remove(0)
                nums.append(0)

        return nums

        # Time: O(n^2)
        # Space: O(1)

        