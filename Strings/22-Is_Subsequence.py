
# LeetCode 392: Is Subsequence
# Difficulty: Easy
# Topic: Strings, Two Pointers
# Day: 22
#
# Problem:
# Given two strings s and t, determine whether s is a
# subsequence of t.
#
# A subsequence is formed by deleting some characters
# from a string without changing the order of remaining
# characters.
#
# Approach:
# 1. Initialize two pointers i and j.
# 2. Pointer i tracks string s.
# 3. Pointer j tracks string t.
# 4. If s[i] == t[j], move pointer i forward.
# 5. Move pointer j forward in every iteration.
# 6. If all characters of s are matched, return True.
# 7. Otherwise, return False.
#
# Time Complexity: O(n)
# Space Complexity: O(1)


class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        i = 0
        j = 0

        while i < len(s) and j < len(t):

            if s[i] == t[j]:
                i += 1

            j += 1

        return i == len(s)


# Test Cases
obj = Solution()

s = "abc"
t = "ahbgdc"

result = obj.isSubsequence(s, t)
print("Output:", result)
