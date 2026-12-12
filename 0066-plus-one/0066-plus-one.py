class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:

        len_digits = len(digits)
        
        for i in range(len_digits - 1, -1, -1):

            # if first element is 9
            if digits[i] == 9 and i == 0:
                digits[i] = 1
                digits.append(0)

            # if there was a 9 and it is not in the first
            elif digits[i] == 9:
                digits[i] = 0

            else:
                digits[i] = digits[i] + 1
                break

        return digits

        # Time: O(n)
        # Space: O(1)