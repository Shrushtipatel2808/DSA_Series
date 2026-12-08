
# LeetCode 171: Excel Sheet Column Number
# Difficulty: Easy
# Topic: Strings, Math
# Day: 30
#
# Problem:
# Given a string columnTitle representing an Excel
# column title, return its corresponding column number.
#
# Approach:
# 1. Initialize result = 0.
# 2. Iterate through each character in the string.
# 3. Convert the character into its numeric value.
# 4. Multiply the previous result by 26.
# 5. Add the current character value.
# 6. Return the final result.
#
# Time Complexity: O(n)
# Space Complexity: O(1)


class Solution:
    def titleToNumber(self, columnTitle):

        result = 0

        for char in columnTitle:
            value = ord(char) - ord('A') + 1

            result = result * 26 + value

        return result


# Test Cases
obj = Solution()

columnTitle = "AB"

result = obj.titleToNumber(columnTitle)
print("Output:", result)
