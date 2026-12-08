class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """

        len_haystack = len(haystack)
        len_needle = len(needle)

        if 1 > len_haystack and len_needle > 10 ** 4:
            return

        for i in range(len_haystack):
            word = haystack[i : len_needle + i]

            if haystack.isupper() or needle.isupper():
                return
            
            if needle == word:
                return i

        return -1

        # Time: O(n)
        # Space: O(1)