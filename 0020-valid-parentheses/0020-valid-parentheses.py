class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        len_s = len(s)
        if len_s < 1 and len_s > 10 ** 4:
            return False
        
        stack = []
        close_to_open = {")": "(", "}": "{", "]": "["}
        
        for c in s:
            if c in close_to_open:
                if stack and stack[-1] == close_to_open[c]:
                    stack.pop()

                else:
                    return False

            elif c in ["(", "{", "["]:
                stack.append(c)

        if not stack:
            return True

        else:
            return False
        # Time: O(n)
        # Space: O(n)