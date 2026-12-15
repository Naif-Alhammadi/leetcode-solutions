class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        len_num1 = len(num1)
        len_num2 = len(num2)

        r1 = len_num1 - 1
        r2 = len_num2 - 1
        carrie = 0
        stack = []


        while r1 >= 0 or r2 >=0:
            current_r1 = ord(num1[r1]) - 48 if r1 >= 0 else 0
            current_r2 = ord(num2[r2]) - 48 if r2 >= 0 else 0

            sum = current_r1 + current_r2 + carrie

            stack.append(str(sum % 10))

            carrie = sum // 10

            r1 -= 1
            r2 -= 1


        if carrie:
            stack.append(str(carrie))

        return "".join(reversed(stack))
            
        # Time: O(n + m)
        # Space: O(n + m)