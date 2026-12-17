class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        len_haystack = len(haystack)
        len_needle = len(needle)

        if 1 > len_haystack and len_needle > 10 ** 4:
            return

        for i in range(len_haystack - len_needle + 1):
            word = haystack[i : len_needle + i]

            if haystack.isupper() or needle.isupper():
                return
            
            if needle == word:
                return i

        return -1

        # Time: O(n * m)
        # Space: O(m) -> for the new string of the slicing