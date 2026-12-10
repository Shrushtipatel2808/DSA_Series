
# LeetCode 796: Rotate String
# Difficulty: Easy
# Topic: Strings, String Manipulation
# Day: 32
#
# Problem:
# Given two strings s and goal, return True if s can
# become goal after some number of left rotations.
#
# Approach:
# 1. Check whether lengths of both strings are equal.
# 2. If lengths are different, return False.
# 3. Concatenate s with itself.
# 4. Check whether goal exists in the concatenated string.
# 5. If it exists, return True; otherwise, False.
#
# Time Complexity: O(n)
# Space Complexity: O(n)


class Solution:
    def rotateString(self, s, goal):

        if len(s) != len(goal):
            return False

        new_string = s + s

        if goal in new_string:
            return True
        else:
            return False


# Test Cases
obj = Solution()

s = "abcde"
goal = "cdeab"

result = obj.rotateString(s, goal)
print("Output:", result)
