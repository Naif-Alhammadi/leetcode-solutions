class Solution(object):
    def singleNumber(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        length = len(nums)
        if length < 1 or length > 3 * 10 ** 4:
            return

        matched = {}
        
        for num in nums:
            if num < -3 * 10 ** 4 or num > 3 * 10 ** 4:
                return

            if not matched:
                matched[num] = ""
                continue

            if num in matched:
                matched[num] = num

            else:
                matched[num] = ""


        for num in matched:
            if matched[num] == "":
                return num

        # Time: O(n)
        # Space: O(n)