class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:

        smallest_word = len(strs[0])

        for word in strs:
            if len(word) < smallest_word:
                smallest_word = len(word)

        prefix = ""
        for i in range(smallest_word):
            char = strs[0][i]

            for j in range(len(strs)):
                if strs[j][i] != char:
                    return prefix

                if j == len(strs) - 1:
                    prefix += char

        return prefix

    # Time: O(n * min(arr))
    # Space: O(min(arr))
