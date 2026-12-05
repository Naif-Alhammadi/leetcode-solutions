class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """

        nums_len = len(nums)

        if 1 > nums_len < 104:
            return

        i = 0
        size = nums_len

        while(True):
            if -231 > nums[i] > 231 - 1:
                return
            
            if(nums[i] == 0):
                for j in range(i, nums_len - 1):
                    nums[j] = nums[j + 1]
                    nums[j + 1] = 0
                size -= 1
                if(i == size):
                    break
                continue
            i += 1
            if(i == size):
                break

        return nums

    # Time: O(n^2)
    # Space: O(1)
        