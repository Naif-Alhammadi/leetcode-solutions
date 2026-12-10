class Solution(object):
    def reverseString(self, s):
        """
        :type s: List[str]
        :rtype: None Do not return anything, modify s in-place instead.
        """

        len_s = len(s)
        if 1 > len_s > 105:
            return

        for i in range(len_s / 2):
            temp = s[i]
            s[i] = s[len_s - i - 1]
            s[len_s - i - 1] = temp

        return s

        # Time: O(n)
        # Space: O(1)