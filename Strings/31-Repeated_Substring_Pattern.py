
# LeetCode 459: Repeated Substring Pattern
# Difficulty: Easy
# Topic: Strings, String Manipulation
# Day: 31
#
# Problem:
# Given a string s, check whether it can be constructed
# by repeating one of its substrings multiple times.
#
# Approach:
# 1. Concatenate the string with itself.
# 2. Remove the first and last characters.
# 3. Check whether the original string exists
#    in the remaining string.
# 4. If it exists, return True.
# 5. Otherwise, return False.
#
# Time Complexity: O(n)
# Space Complexity: O(n)


class Solution:
    def repeatedSubstringPattern(self, s):

        new_string = (s + s)[1:-1]

        if s in new_string:
            return True
        else:
            return False


# Test Cases
obj = Solution()

s = "abab"

result = obj.repeatedSubstringPattern(s)
print("Output:", result)
