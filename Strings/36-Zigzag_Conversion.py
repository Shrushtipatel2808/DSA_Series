
# LeetCode 6: Zigzag Conversion
# Difficulty: Medium
# Topic: Strings, Simulation
# Day: 36
#
# Problem:
# Given a string s and an integer numRows, arrange the
# characters in a zigzag pattern and read row by row.
#
# Approach:
# 1. If numRows is 1, return the original string.
# 2. Create an empty list for each row.
# 3. Initialize current_row = 0 and direction = 1.
# 4. Add each character to its current row.
# 5. Change direction at the first and last rows.
# 6. Move up or down according to the direction.
# 7. Join all rows and return the result.
#
# Time Complexity: O(n)
# Space Complexity: O(n)


class Solution:
    def convert(self, s, numRows):

        if numRows == 1 or numRows >= len(s):
            return s

        rows = [""] * numRows

        current_row = 0
        direction = 1

        for char in s:

            rows[current_row] += char

            if current_row == 0:
                direction = 1

            elif current_row == numRows - 1:
                direction = -1

            current_row += direction

        return "".join(rows)


# Test Cases
obj = Solution()

s = "PAYPALISHIRING"
numRows = 3

result = obj.convert(s, numRows)
print("Output:", result)
