class Solution:
    def lengthOfLastWord(self, s: str) -> int:

        if 1 > len(s) > 10 ** 4:
            return

        if not s:
            return

        strip_s = s.strip()
        len_s = len(strip_s)


        stack = list()
        last_word = ""

        for i in range(len_s - 1, -1, -1):
            
            if not (strip_s[i].isascii() and strip_s[i].isalpha() or strip_s[i] == " "):
                return

            if strip_s[i] == ' ':
                break

            stack += strip_s[i]

        while stack:
            last_word += stack.pop()

        return len(last_word)

    # Time: O(n)
    # Sapce: O(n)